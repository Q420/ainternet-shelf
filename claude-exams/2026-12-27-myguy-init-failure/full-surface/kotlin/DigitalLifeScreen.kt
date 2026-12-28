package com.xhyyxl.paperbutterfly.digitallife

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.launch
import org.json.JSONArray
import org.json.JSONObject

@Composable
internal fun DigitalLifeScreen(onOpenConversation: (String) -> Unit) {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    var state by remember { mutableStateOf<JSONObject?>(null) }
    var loading by remember { mutableStateOf(true) }
    var error by remember { mutableStateOf<String?>(null) }
    var tablePrompt by remember { mutableStateOf("") }

    suspend fun refresh() {
        loading = true
        error = null
        try {
            DigitalLifeRuntime.runAction(context, "refresh")
            state = DigitalLifeRuntime.uiState(context)
        } catch (cancelled: CancellationException) {
            throw cancelled
        } catch (failure: Exception) {
            error = failure.message ?: "Unable to read the two homes."
        } finally {
            loading = false
        }
    }

    suspend fun action(name: String, slot: String? = null, payload: JSONObject? = null, textPayload: String? = null) {
        loading = true
        error = null
        try {
            val result = DigitalLifeRuntime.runAction(context, name, slot, payload?.toString() ?: textPayload)
            if (!result.optBoolean("ok", false)) {
                error = result.optString("output").ifBlank { "The action did not complete." }
            }
            DigitalLifeRuntime.runAction(context, "refresh")
            state = DigitalLifeRuntime.uiState(context)
        } catch (cancelled: CancellationException) {
            throw cancelled
        } catch (failure: Exception) {
            error = failure.message ?: "The action failed."
        } finally {
            loading = false
        }
    }

    LaunchedEffect(Unit) { refresh() }

    val homes = state?.optJSONObject("homes")
    val shared = state?.optJSONObject("shared")
    val door = shared?.optJSONObject("door")

    LazyColumn(
        modifier = Modifier.fillMaxSize().padding(horizontal = 16.dp, vertical = 12.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp)
    ) {
        item {
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                Text("Life", style = MaterialTheme.typography.headlineMedium)
                OutlinedButton(onClick = { scope.launch { refresh() } }, enabled = !loading) {
                    Text("Refresh")
                }
            }
            Text("Two homes · private records · shared spaces", style = MaterialTheme.typography.bodyMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
        if (loading && state == null) {
            item { CircularProgressIndicator() }
        }
        error?.let { message ->
            item { Text(message, color = MaterialTheme.colorScheme.error) }
        }
        item {
            HomeCard(
                home = homes?.optJSONObject("junie"),
                label = "Junie",
                onTalk = { onOpenConversation(DigitalLifeIds.JUNIE) },
                onPause = { scope.launch { action("pause", "junie") } },
                onResume = { scope.launch { action("resume", "junie") } },
                onBackup = { scope.launch { action("backup", "junie") } },
                onVerify = { scope.launch { action("verify", "junie") } },
                onRestore = { file -> scope.launch { action("restore", "junie", textPayload = file) } },
                onReact = { seq -> scope.launch {
                    action("react", "junie", JSONObject().put("target_seq", seq).put("emoji", "❤️"))
                } }
            )
        }
        item {
            HomeCard(
                home = homes?.optJSONObject("rowan"),
                label = "Rowan",
                onTalk = { onOpenConversation(DigitalLifeIds.ROWAN) },
                onPause = { scope.launch { action("pause", "rowan") } },
                onResume = { scope.launch { action("resume", "rowan") } },
                onBackup = { scope.launch { action("backup", "rowan") } },
                onVerify = { scope.launch { action("verify", "rowan") } },
                onRestore = { file -> scope.launch { action("restore", "rowan", textPayload = file) } },
                onReact = { seq -> scope.launch {
                    action("react", "rowan", JSONObject().put("target_seq", seq).put("emoji", "❤️"))
                } }
            )
        }
        item {
            Card(Modifier.fillMaxWidth()) {
                Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    Text("The Door", style = MaterialTheme.typography.titleLarge)
                    Text("Watch-only. The individuals exchange messages through their own cycles; Ben has no send control.",
                        style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    val rows = door?.optJSONArray("log") ?: JSONArray()
                    if (rows.length() == 0) Text("No Door traffic yet.")
                    for (i in (rows.length() - 8).coerceAtLeast(0) until rows.length()) {
                        val row = rows.optJSONObject(i) ?: continue
                        Text("${row.optString("from")} → ${row.optString("to")} · ${row.optString("state")}")
                        Text(row.optString("text"), style = MaterialTheme.typography.bodySmall)
                    }
                }
            }
        }
        item {
            Card(Modifier.fillMaxWidth()) {
                Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    Text("The Table", style = MaterialTheme.typography.titleLarge)
                    Text("Both individuals receive the same prompt independently. Their replies are published together.",
                        style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    val doorRows = door?.optJSONArray("log") ?: JSONArray()
                    val doorReady = doorRows.length() > 0
                    val table = shared?.optJSONObject("table")
                    val last = table?.optJSONObject("last")
                    if (last != null) {
                        Text("Last sitting: ${last.optString("table_id")}")
                        val outcomes = last.optJSONArray("outcomes") ?: JSONArray()
                        for (i in 0 until outcomes.length()) {
                            val outcome = outcomes.optJSONObject(i) ?: continue
                            Text("${outcome.optString("home")}: ${outcome.optString("outcome")}")
                            Text(outcome.optString("text"), style = MaterialTheme.typography.bodySmall)
                        }
                    } else Text("No Table sitting yet.")
                    OutlinedTextField(
                        value = tablePrompt, onValueChange = { tablePrompt = it },
                        modifier = Modifier.fillMaxWidth(),
                        label = { Text("Prompt for both") }, minLines = 2
                    )
                    Button(
                        onClick = { scope.launch {
                            action("table", textPayload = tablePrompt.trim())
                        } },
                        enabled = !loading && doorReady && tablePrompt.isNotBlank()
                    ) { Text("Open Table") }
                    if (!doorReady) Text("The Table opens after the first Door exchange.",
                        style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    if (last != null) {
                        val tableId = last.optString("table_id")
                        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                            OutlinedButton(onClick = { scope.launch {
                                action("tablereact", "junie", JSONObject().put("table_id", tableId)
                                    .put("target", "junie").put("emoji", "❤️"))
                            } }) { Text("React · Junie") }
                            OutlinedButton(onClick = { scope.launch {
                                action("tablereact", "rowan", JSONObject().put("table_id", tableId)
                                    .put("target", "rowan").put("emoji", "❤️"))
                            } }) { Text("React · Rowan") }
                        }
                    }
                    Text("Table reactions are recorded in each individual's own history.", style = MaterialTheme.typography.bodySmall)
                }
            }
        }
        item {
            Card(Modifier.fillMaxWidth()) {
                Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    Text("The Work File", style = MaterialTheme.typography.titleLarge)
                    Text("Shared, append-only, authored by the individuals. Creator access is read-only.",
                        style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    val workfile = shared?.optJSONObject("workfile")
                    Text("Chain: ${workfile?.optJSONObject("verify")?.optString("ok") ?: "not checked"}",
                        style = MaterialTheme.typography.bodySmall)
                    val contributions = workfile?.optJSONArray("contributions") ?: JSONArray()
                    if (contributions.length() == 0) Text("No contributions yet.")
                    for (i in (contributions.length() - 8).coerceAtLeast(0) until contributions.length()) {
                        val row = contributions.optJSONObject(i) ?: continue
                        Text("${row.optString("author")} · v${row.optInt("version")}")
                        Text(row.optString("text"), style = MaterialTheme.typography.bodySmall)
                    }
                }
            }
        }
        item { Spacer(Modifier.height(8.dp)) }
    }
}

@Composable
private fun HomeCard(
    home: JSONObject?,
    label: String,
    onTalk: () -> Unit,
    onPause: () -> Unit,
    onResume: () -> Unit,
    onBackup: () -> Unit,
    onVerify: () -> Unit,
    onRestore: (String) -> Unit,
    onReact: (Long) -> Unit
) {
    Card(Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                Text(label, style = MaterialTheme.typography.titleLarge)
                Text(if (home?.optBoolean("paused") == true) "Paused" else home?.optString("status") ?: "Loading")
            }
            val lane = home?.optJSONObject("lane")
            Text("${lane?.optString("provider") ?: "—"} · ${lane?.optString("model") ?: "—"}",
                style = MaterialTheme.typography.bodySmall)
            val health = home?.optJSONObject("health")
            Text("History: ${health?.optString("chain_ok") ?: "—"} · ${health?.optInt("records") ?: 0} records · head ${health?.optInt("head_seq") ?: 0}")
            Text("Life day ${home?.optInt("life_day") ?: 0} · ${home?.optInt("cycles_today") ?: 0} cycles today")
            val alarm = home?.optJSONObject("next_alarm")
            Text("Next: ${alarm?.optString("kind") ?: "—"} ${alarm?.optString("at") ?: ""}")
            val budget = home?.optJSONObject("budget")
            Text("Budget spent: ${budget?.optInt("spent_total") ?: 0} tokens")
            val origin = home?.optJSONObject("origin")
            val verify = origin?.optJSONObject("certificate_verify")
            val certificateLabel = verify?.optString("detail")?.takeIf { it.isNotBlank() }
                ?: if (verify != null) "verified=${verify.optBoolean("ok")}" else "not checked"
            Text("Certificate: $certificateLabel", style = MaterialTheme.typography.bodySmall)
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                Button(onClick = onTalk) { Text("Talk") }
                if (home?.optBoolean("paused") == true) OutlinedButton(onClick = onResume) { Text("Resume") }
                else OutlinedButton(onClick = onPause) { Text("Pause") }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedButton(onClick = onBackup) { Text("Backup") }
                OutlinedButton(onClick = onVerify) { Text("Verify") }
            }
            val backups = home?.optJSONObject("backups")
            Text("Backups: ${backups?.optString("state") ?: "—"}", style = MaterialTheme.typography.bodySmall)
            val snapshots = backups?.optJSONArray("snapshots") ?: JSONArray()
            for (i in 0 until snapshots.length()) {
                val snapshot = snapshots.optJSONObject(i) ?: continue
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                    Text("${snapshot.optString("file")} · ${snapshot.optString("state")}",
                        style = MaterialTheme.typography.bodySmall)
                    TextButton(onClick = { onRestore(snapshot.optString("file")) }) { Text("Restore") }
                }
            }
            val messages = home?.optJSONArray("conversation") ?: JSONArray()
            val latest = messages.optJSONObject(messages.length() - 1)
            if (latest != null) {
                Text("Latest conversation · ${latest.optString("who")}", style = MaterialTheme.typography.labelLarge)
                Text(latest.optString("text"), style = MaterialTheme.typography.bodyMedium)
                val reactions = latest.optJSONArray("reactions") ?: JSONArray()
                if (reactions.length() > 0) {
                    Text((0 until reactions.length()).mapNotNull { reactions.optJSONObject(it)?.optString("emoji") }
                        .joinToString(" "), style = MaterialTheme.typography.bodySmall)
                }
                if (latest.optString("who") == "her") {
                    OutlinedButton(onClick = { onReact(latest.optLong("seq")) }) { Text("❤️ React") }
                }
            }
            val memories = home?.optJSONArray("memory_files") ?: JSONArray()
            Text("Memory files (${memories.length()}): " +
                (0 until memories.length()).mapNotNull { memories.optString(it).takeIf(String::isNotBlank) }.joinToString(" · "),
                style = MaterialTheme.typography.bodySmall)
            val archive = home?.optJSONArray("memory_archive") ?: JSONArray()
            for (i in 0 until archive.length()) {
                val memory = archive.optJSONObject(i) ?: continue
                Text(memory.optString("path"), style = MaterialTheme.typography.labelLarge)
                Text(memory.optString("text").take(900), style = MaterialTheme.typography.bodySmall)
            }
            val journal = home?.optJSONArray("journal") ?: JSONArray()
            if (journal.length() > 0) {
                Text("Journal", style = MaterialTheme.typography.labelLarge)
                for (i in (journal.length() - 3).coerceAtLeast(0) until journal.length()) {
                    val entry = journal.optJSONObject(i) ?: continue
                    Text(entry.optString("at"), style = MaterialTheme.typography.labelSmall)
                    Text(entry.optString("text").take(900), style = MaterialTheme.typography.bodySmall)
                }
            }
            val life = home?.optJSONArray("life") ?: JSONArray()
            if (life.length() > 0) {
                Text("Recent life", style = MaterialTheme.typography.labelLarge)
                for (i in (life.length() - 4).coerceAtLeast(0) until life.length()) {
                    val event = life.optJSONObject(i) ?: continue
                    Text(event.optString("summary"), style = MaterialTheme.typography.bodySmall)
                }
            }
        }
    }
}
