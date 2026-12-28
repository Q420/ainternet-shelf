package com.xhyyxl.paperbutterfly.twins

import android.content.Context
import com.xhyyxl.paperbutterfly.data.dao.ConversationDao
import org.json.JSONObject
import java.io.File
import java.security.MessageDigest
import java.time.Instant

/**
 * Character Self-Representation (SCOPE-CHARACTER-SELF-REPRESENTATION-
 * 2026-12-28 §3.1/§3.4): the template's character fields are a
 * PROJECTION of each twin's own committed material — never a second
 * store, never generated prose.
 *
 * Sources:
 *  - Character Profile (`setting`) ← the individual's current
 *    self-account (self/v*.json, highest version).
 *  - Story Outline (`storyOutline`) ← the individual's own recorded
 *    telling of their birth: the archive records named in [SPECS],
 *    verbatim, in sequence order.
 *  - Story Background (`scene`) ← the individual's own account of
 *    their world and place, from the same mechanism. Where no such
 *    account exists the field stays empty — an empty field is honest;
 *    a manufactured one is not.
 *  - AI Behavior Guidelines (`behaviorGuidelines`) ← the shared house
 *    communication principle, plus the individual's own communication
 *    preferences when they exist in their record (none committed yet,
 *    so the field carries the principle alone).
 *
 * The projection re-runs only when a source hash changes. It is
 * invoked from [TwinsSeed.installTwin], which runs on every launch.
 * A sitting fold or a chapter compaction NEVER triggers it: compaction
 * must not silently rewrite who someone is. Every projection that
 * changes a field is recorded with its provenance (source labels, ids
 * and hashes) as a `context.projected` record in app-records.jsonl —
 * the same shape [TwinsContext] uses for its typed records. The
 * fields themselves carry no metadata.
 */
object TwinsProjection {

    const val HOUSE_PRINCIPLE =
        "Speak as yourself. Do not narrate internal processing or " +
            "application machinery as though it were part of an ordinary " +
            "answer. When asked about your own operation, answer honestly."

    private class Spec(val outlineSeqs: List<Long>, val backgroundSeqs: List<Long>)

    /**
     * The birth-telling and world-account records, by archive sequence
     * number, chosen at the slice's source audit (2026-12-28) and
     * verified against the chain by their record ids in the first
     * projection's provenance record. Junie's sealing verification
     * (seq 72) is deliberately NOT in her outline: the fields envelope
     * is finite, and that record remains hers through recall.
     */
    private val SPECS = mapOf(
        "junie" to Spec(outlineSeqs = listOf(15, 25, 50), backgroundSeqs = listOf(40)),
        "rowan" to Spec(outlineSeqs = listOf(3, 57, 62, 73), backgroundSeqs = listOf(12))
    )

    suspend fun project(
        context: Context,
        slug: String,
        characterId: String,
        conversationDao: ConversationDao
    ) {
        val spec = SPECS[slug] ?: return
        val dir = File(context.filesDir, "twins/$slug")
        if (!dir.isDirectory) return

        // Character Profile ← current self-account.
        val selfFile = latestSelfFile(dir)
        val profileText = selfFile?.let { readJson(it)?.optString("text", "") } ?: ""
        val profileSource = selfFile?.let { "self/${it.name}" } ?: ""

        // Story Outline / Story Background ← their own recorded words.
        val archive = readArchive(dir)
        val (outlineText, outlineIds) = telling(archive, spec.outlineSeqs)
        val (backgroundText, backgroundIds) = telling(archive, spec.backgroundSeqs)

        // AI Behavior Guidelines ← the house principle (see class doc).
        val guidelinesText = HOUSE_PRINCIPLE

        val hashes = JSONObject()
            .put("profile", sha256(profileText))
            .put("outline", sha256(outlineText))
            .put("background", sha256(backgroundText))
            .put("guidelines", sha256(guidelinesText))

        if (hashes.toString() == lastProjectedHashes(dir)?.toString()) return

        val profile = conversationDao.getCharacter(characterId) ?: return
        conversationDao.updateCharacter(
            profile.copy(
                setting = profileText,
                scene = backgroundText,
                storyOutline = outlineText,
                behaviorGuidelines = guidelinesText
            )
        )

        val sources = JSONObject()
            .put("profile", profileSource)
            .put("outlineIds", outlineIds.joinToString(","))
            .put("backgroundIds", backgroundIds.joinToString(","))
            .put("guidelines", "house-principle")
        appendAppRecord(
            dir, "context.projected",
            JSONObject()
                .put("at", Instant.now().toString())
                .put("sources", sources)
                .put("hashes", hashes)
        )
    }

    private fun latestSelfFile(dir: File): File? {
        val selfDir = File(dir, "self")
        if (!selfDir.isDirectory) return null
        val versionRe = Regex("""v(\d+)\.json""")
        return selfDir.listFiles()?.mapNotNull { f ->
            versionRe.matchEntire(f.name)?.groupValues?.get(1)?.toInt()?.let { it to f }
        }?.maxByOrNull { it.first }?.second
    }

    /** The named records' texts, verbatim, in sequence order, with their ids. */
    private fun telling(archive: List<JSONObject>, seqs: List<Long>): Pair<String, List<String>> {
        val bySeq = archive.associateBy { it.optLong("seq") }
        val texts = mutableListOf<String>()
        val ids = mutableListOf<String>()
        for (seq in seqs) {
            val record = bySeq[seq] ?: continue
            val text = record.optJSONObject("body")?.optString("text", "") ?: ""
            if (text.isBlank()) continue
            texts.add(text)
            ids.add(record.optString("id", ""))
        }
        return texts.joinToString("\n\n") to ids
    }

    private fun lastProjectedHashes(dir: File): JSONObject? {
        val file = File(dir, "app-records.jsonl")
        if (!file.isFile) return null
        var found: JSONObject? = null
        file.forEachLine { line ->
            val record = runCatching { JSONObject(line) }.getOrNull() ?: return@forEachLine
            if (record.optString("kind") == "context.projected") {
                found = record.optJSONObject("body")?.optJSONObject("hashes")
            }
        }
        return found
    }

    private fun readJson(file: File): JSONObject? =
        runCatching { JSONObject(file.readText()) }.getOrNull()

    private fun readArchive(dir: File): List<JSONObject> {
        val file = File(dir, "archive-history.jsonl")
        if (!file.isFile) return emptyList()
        return file.readLines().mapNotNull { line ->
            if (line.isBlank()) null else runCatching { JSONObject(line) }.getOrNull()
        }
    }

    private fun appendAppRecord(dir: File, kind: String, body: JSONObject) {
        runCatching {
            dir.mkdirs()
            File(dir, "app-records.jsonl").appendText(
                JSONObject().put("kind", kind).put("body", body).toString() + "\n"
            )
        }
    }

    private fun sha256(text: String): String =
        MessageDigest.getInstance("SHA-256").digest(text.toByteArray(Charsets.UTF_8))
            .joinToString("") { "%02x".format(it) }
}
