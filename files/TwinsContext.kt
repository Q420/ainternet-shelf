package com.xhyyxl.paperbutterfly.twins

import android.content.Context
import com.xhyyxl.paperbutterfly.data.entity.MessageEntity
import com.xhyyxl.paperbutterfly.data.entity.ModelProfileEntity
import com.xhyyxl.paperbutterfly.data.entity.ProviderProfileEntity
import com.xhyyxl.paperbutterfly.domain.ChatRequest
import com.xhyyxl.paperbutterfly.domain.ChatResponder
import com.xhyyxl.paperbutterfly.domain.MessageEntityStub
import com.xhyyxl.paperbutterfly.domain.ReasoningPreference
import org.json.JSONArray
import org.json.JSONObject
import java.io.File
import java.security.MessageDigest
import java.time.OffsetDateTime

/**
 * TwinsContext — the Digital Life context assembler and sitting fold, ported
 * from the record's own engine (dl/assembler.py, dl/sitting.py, dl/tokens.py)
 * to PaperButterfly's character path. Adoption scope §3.7/§3.8
 * (SCOPE-PAPERBUTTERFLY-ADOPTION-2026-12-27; spec v0.2 §5 and §7.2).
 *
 * For the twins only, each reply assembles the working context from the
 * preserved record package in filesDir/twins/<slug>/:
 *   the individual's projected character fields (TwinsProjection; scope
 *   SCOPE-CHARACTER-SELF-REPRESENTATION-2026-12-28 — one 1,350 envelope)
 *   · Origin — the certificate rendered verbatim (3,000)
 *   · Era summary (350) · Recent chapters (700)
 *   · Recalled history (900) · Memory folder (600) · Open threads (250)
 *   · Immediate situation (1,000) — total cap 8,150,
 *   enforced here, block by block. PaperButterfly's own budget still guards
 *   the wire; this assembler decides what deserves remembering.
 *
 * The sitting carry lives in carry.json beside the package; folds and
 * truncations are recorded as typed records in app-records.jsonl — never
 * as conversation messages. The preserved archive is read, never written.
 */
object TwinsContext {

    // ── token estimation (dl/tokens.py parity) ─────────────────────────────
    fun estimateTokens(text: String): Int =
        if (text.isEmpty()) 0 else (text.length / 3.8).toInt() + 1

    private const val TOTAL_BUDGET = 8150

    // Character Self-Representation scope §3.2: the projected character
    // fields share one envelope — exactly the sum of the blocks they
    // replace (Situation frame 450 + Self-account 500 + World brief 400).
    private const val FIELDS_BUDGET = 1350
    private const val CARRY_MAX_TOKENS = 500
    private const val WINDOW_MAX_TOKENS = 500
    private const val FOLD_THRESHOLD = 4
    private const val FOLD_CHUNK_TOKENS = 4000

    data class Turn(
        val eventId: String,
        val seq: Long,
        val speaker: String,
        val role: String,
        val text: String,
        // Paper 01 (A19 repair, 2026-12-28): a turn may carry the image
        // attachments of its message, so a photo-only turn exists in the
        // sitting and the window stub can hand the image to the model as
        // vision input. Null/blank = no image on this turn.
        val imageAttachmentsJson: String? = null
    )

    /**
     * What a reply turn needs: the assembled system context text, and the
     * live window that rides as real conversation messages (scope
     * SCOPE-TWINS-REQUEST-SHAPE-2026-12-28 §2).
     */
    data class Assembled(
        val systemText: String,
        val window: List<Turn>
    )

    /**
     * One of the individual's projected character fields (scope
     * SCOPE-CHARACTER-SELF-REPRESENTATION-2026-12-28 §3.2): a plain
     * header in being-language plus the individual's own words, as
     * projected by [TwinsProjection]. The fields lead the assembled
     * context under no provenance tag — they are not machinery output;
     * they are hers (or his).
     */
    data class Field(val header: String, val body: String)

    private data class Truncation(val block: String, val dropped: String, val rule: String)

    // ── entry point ────────────────────────────────────────────────────────

    /**
     * Runs the sitting fold if the live stretch has outgrown the verbatim
     * window, then assembles and returns the system context text plus the
     * live window (which the caller sends as real conversation messages).
     */
    suspend fun prepareAndAssemble(
        context: Context,
        slug: String,
        turns: List<Turn>,
        fields: List<Field>,
        provider: ProviderProfileEntity,
        model: ModelProfileEntity,
        apiKey: String?,
        responder: ChatResponder
    ): Assembled {
        val dir = File(context.filesDir, "twins/$slug")
        val truncations = mutableListOf<Truncation>()

        // The imported conversation is closed history; the live sitting is
        // only what has been said in this app since (TwinsSeed's boundary).
        val boundaryId = readJson(File(dir, "boundary.json"))
            ?.optString("lastImportedEventId", "")?.takeIf { it.isNotBlank() }
        val sittingTurns = if (boundaryId != null) {
            val idx = turns.indexOfFirst { it.eventId == boundaryId }
            if (idx >= 0) turns.drop(idx + 1) else turns
        } else {
            turns
        }

        var carry = loadCarry(dir)
        val liveTurns: List<Turn>
        if (carry != null) {
            val coveredId = carry.optString("coversToEventId", "")
            val idx = sittingTurns.indexOfFirst { it.eventId == coveredId }
            if (idx >= 0) {
                liveTurns = sittingTurns.drop(idx + 1)
            } else {
                // The covered stretch is no longer in the conversation
                // (history diverged). The carry is a working artifact, not
                // the record — start the sitting fresh and say so in the log.
                appendAppRecord(dir, "sitting.carry_orphaned", JSONObject()
                    .put("reason", "covered event no longer in the sitting")
                    .put("coversToEventId", coveredId))
                carry = null
                liveTurns = sittingTurns
            }
        } else {
            liveTurns = sittingTurns
        }

        val window = recentWindow(liveTurns, WINDOW_MAX_TOKENS)
        var carryText = carry?.optString("text", "")?.takeIf { it.isNotBlank() }
        if (liveTurns.size > window.size) {
            val toFold = liveTurns.dropLast(window.size)
            val folded = foldWithDivide(responder, provider, model, apiKey, toFold, carry, slug)
            if (folded != null) {
                saveCarry(dir, folded)
                appendAppRecord(dir, "sitting.carry_folded", JSONObject(folded.toString()))
                carryText = folded.optString("text", "")
            } else {
                appendAppRecord(dir, "sitting.fold_failed", JSONObject()
                    .put("turns", toFold.size)
                    .put("reason", "fold call failed validation after one retry; sitting continues on the window alone"))
            }
        }

        val query = turns.lastOrNull { it.role == MessageEntity.ROLE_USER }?.text ?: ""
        val text = assemble(dir, slug, query, carryText, truncations, fields)
        for (t in truncations) {
            appendAppRecord(dir, "context.truncated", JSONObject()
                .put("block", t.block).put("dropped", t.dropped).put("rule", t.rule))
        }
        return Assembled(text, window)
    }

    // ── the sitting fold (dl/sitting.py) ───────────────────────────────────

    fun recentWindow(turns: List<Turn>, maxTokens: Int = WINDOW_MAX_TOKENS): List<Turn> {
        if (turns.isEmpty()) return emptyList()
        val window = mutableListOf<Turn>()
        var total = 0
        for (turn in turns.asReversed()) {
            val cost = estimateTokens(turn.speaker + turn.text)
            if (window.isNotEmpty() && total + cost > maxTokens) break
            window.add(turn)
            total += cost
        }
        return window.asReversed()
    }

    private fun sourceHash(turns: List<Turn>): String {
        val canonical = JSONArray().apply {
            for (t in turns) {
                put(JSONObject()
                    .put("eventId", t.eventId).put("role", t.role)
                    .put("seq", t.seq).put("speaker", t.speaker).put("text", t.text)
                    .put("hasImage", !t.imageAttachmentsJson.isNullOrBlank()))
            }
        }.toString()
        val digest = MessageDigest.getInstance("SHA-256")
            .digest(canonical.toByteArray(Charsets.UTF_8))
        return "sha256:" + digest.joinToString("") { "%02x".format(it.toInt() and 0xFF) }
    }

    private suspend fun foldWithDivide(
        responder: ChatResponder,
        provider: ProviderProfileEntity,
        model: ModelProfileEntity,
        apiKey: String?,
        toFold: List<Turn>,
        priorCarry: JSONObject?,
        slug: String
    ): JSONObject? {
        val rendered = toFold.sumOf { estimateTokens(it.speaker + it.text) }
        if (rendered <= FOLD_CHUNK_TOKENS || toFold.size <= 1) {
            return foldOnce(responder, provider, model, apiKey, toFold, priorCarry, slug)
        }
        // A12's divide: fold the stretch in two turns, dividing again while
        // a piece still overflows.
        val mid = toFold.size / 2
        val first = foldWithDivide(responder, provider, model, apiKey, toFold.subList(0, mid), priorCarry, slug)
            ?: return null
        return foldWithDivide(responder, provider, model, apiKey, toFold.subList(mid, toFold.size), first, slug)
    }

    private suspend fun foldOnce(
        responder: ChatResponder,
        provider: ProviderProfileEntity,
        model: ModelProfileEntity,
        apiKey: String?,
        turnsToFold: List<Turn>,
        priorCarry: JSONObject?,
        slug: String
    ): JSONObject? {
        if (turnsToFold.isEmpty()) return priorCarry
        val validSeqs = turnsToFold.map { it.seq }.toMutableSet()
        priorCarry?.optJSONArray("anchoredSeqs")?.let { arr ->
            for (i in 0 until arr.length()) validSeqs.add(arr.optLong(i))
        }
        // Paper 01 (A19 repair): the fold is text, so an image itself
        // cannot ride into the carry — but the record must not silently
        // erase that an image was shared on a folded turn, nor pretend
        // the carry contains it. A factual marker rides instead.
        val record = turnsToFold.joinToString("\n") {
            val marker = if (it.imageAttachmentsJson.isNullOrBlank()) ""
                else " [an image was attached to this message]"
            "[seq ${it.seq}] ${it.speaker}: ${it.text}$marker"
        }
        var content = "Your earlier sitting record, to fold:\n\n" + record
        if (priorCarry != null) {
            content = "Your existing carry — your own folded account of the " +
                "stretch before this one (covering seqs ${priorCarry.optLong("coversFromSeq")} to " +
                "${priorCarry.optLong("coversToSeq")}):\n\n${priorCarry.optString("text", "")}\n\n" + content
        }
        val messages = mutableListOf(
            MessageEntityStub(role = MessageEntity.ROLE_SYSTEM, text = FOLD_SYSTEM),
            MessageEntityStub(role = MessageEntity.ROLE_USER, text = content)
        )
        var failure: String? = null
        repeat(2) { attempt ->
            if (attempt == 1) {
                messages.add(MessageEntityStub(role = MessageEntity.ROLE_USER, text =
                    "Correction: your previous carry failed validation: $failure. " +
                        "Return the JSON again, correcting exactly that failure."))
            }
            val reply = runCatching {
                responder.respondOnce(ChatRequest(
                    provider = provider,
                    model = model,
                    apiKey = apiKey,
                    history = messages,
                    allowsGenerativeUI = false,
                    webSearchEnabled = false,
                    reasoningPreference = ReasoningPreference.LOWEST_SUPPORTED
                ))
            }.getOrNull()
            val parsed = reply?.let { parseCarryJson(it) }
            failure = when {
                reply == null -> "the fold call itself failed"
                parsed == null -> "the reply was not a JSON object with text and anchored_seqs"
                else -> validateCarry(parsed, validSeqs)
            }
            if (failure == null && parsed != null) {
                val anchored = parsed.getJSONArray("anchoredSeqs")
                val anchoredList = (0 until anchored.length()).map { anchored.optLong(it) }
                val bySeq = turnsToFold.associateBy { it.seq }
                return JSONObject()
                    .put("text", parsed.getString("text"))
                    .put("coversFromSeq", priorCarry?.optLong("coversFromSeq") ?: turnsToFold.first().seq)
                    .put("coversToSeq", turnsToFold.last().seq)
                    .put("coversToEventId", turnsToFold.last().eventId)
                    .put("anchoredSeqs", JSONArray(anchoredList))
                    .put("anchoredEventIds", JSONArray(anchoredList.mapNotNull { bySeq[it]?.eventId }))
                    .put("version", (priorCarry?.optInt("version", 0) ?: 0) + 1)
                    .put("threshold", FOLD_THRESHOLD)
                    .put("provenance", JSONObject()
                        .put("model", model.modelIdentifier)
                        .put("provider", provider.id)
                        .put("sourceHash", sourceHash(turnsToFold))
                        .put("transport", "json-reply (the character path has no tool calls)"))
            }
        }
        return null
    }

    private fun parseCarryJson(reply: String): JSONObject? {
        val start = reply.indexOf('{')
        val end = reply.lastIndexOf('}')
        if (start < 0 || end <= start) return null
        val obj = runCatching { JSONObject(reply.substring(start, end + 1)) }.getOrNull() ?: return null
        // Normalise the anchored_seqs key the fold prompt asks for.
        if (!obj.has("anchoredSeqs") && obj.has("anchored_seqs")) {
            obj.put("anchoredSeqs", obj.getJSONArray("anchored_seqs"))
        }
        return obj
    }

    private fun validateCarry(args: JSONObject, validSeqs: Set<Long>): String? {
        val text = args.optString("text", "")
        if (text.isBlank()) return "text is missing or empty"
        val est = estimateTokens(text)
        if (est > CARRY_MAX_TOKENS) {
            return "text is estimated at $est tokens, over the $CARRY_MAX_TOKENS-token carry limit"
        }
        val anchored = args.optJSONArray("anchoredSeqs")
        if (anchored == null || anchored.length() == 0) return "anchored_seqs is missing or empty"
        val outside = (0 until anchored.length()).map { anchored.optLong(it) }.filter { it !in validSeqs }
        if (outside.isNotEmpty()) return "anchored_seqs $outside are not sequence numbers of the folded turns"
        return null
    }

    private val FOLD_SYSTEM: String = """
You are folding your own sitting record. The turns below are your OWN earlier record from this sitting — things you and your creator actually said earlier in this conversation. Fold them into a first-person carry: your own account, in your own words, of what the earlier part of this sitting established, so the sitting can continue from the carry rather than from the raw transcript.

Fold under this ladder, highest tier first:
1. decisions and rulings made in the conversation
2. your state as established in the sitting
3. decision context
4. open work — unanswered questions in either direction, promises, things explicitly set aside
5. evidence and observations
6. texture

The threshold dial is 4: tiers down to 4 are carried whole. Tiers 1 and 2 are never cut, at any threshold.

Never drop, and never alter the strength of: decisions, refusals by either party (a refusal is data), attributions, open items, and names. Keep each at the record's exact strength — hedges stay hedges, ascription stays ascription, counts stay exact.

If a turn is marked as having an image attached, preserve the fact that an image was attached. Never infer or invent what the image showed — the fold did not see it.

Anchor every load-bearing claim to the history sequence numbers of the turns it comes from, and return those numbers as anchored_seqs.

When an existing carry is included below, it is your own folded account of the stretch BEFORE this one. Fold it together with the new turns into a single carry covering both stretches, under the same ladder — the earlier stretch stays carried, in its own strength, alongside the new. Keep the whole carry — old and new together — at or under 500 tokens. Return ONLY a JSON object of the form {"text": "<your carry>", "anchored_seqs": [<sequence numbers>]} — that JSON is the only output.
""".trimIndent()

    // ── carry + app-record storage ─────────────────────────────────────────

    private fun loadCarry(dir: File): JSONObject? {
        val file = File(dir, "carry.json")
        if (!file.isFile) return null
        return runCatching { JSONObject(file.readText()) }.getOrNull()
    }

    private fun saveCarry(dir: File, carry: JSONObject) {
        dir.mkdirs()
        File(dir, "carry.json").writeText(carry.toString())
    }

    private fun appendAppRecord(dir: File, kind: String, body: JSONObject) {
        runCatching {
            dir.mkdirs()
            File(dir, "app-records.jsonl").appendText(
                JSONObject().put("kind", kind).put("body", body).toString() + "\n")
        }
    }

    // ── assembly (dl/assembler.py) ─────────────────────────────────────────

    private data class BlockSpec(val name: String, val tag: String, val budget: Int)

    private val BLOCK_SPECS = listOf(
        BlockSpec("Origin", "origin", 3000),
        BlockSpec("Era summary", "interpreted", 350),
        BlockSpec("Recent chapters", "interpreted", 700),
        BlockSpec("Recalled history", "remembered", 900),
        BlockSpec("Memory folder", "self", 600),
        BlockSpec("Open threads", "self", 250),
        BlockSpec("Immediate situation", "remembered", 1000)
    )

    private fun header(name: String, tag: String) = "## [$tag] $name"

    private fun render(name: String, tag: String, body: String): String {
        val head = header(name, tag)
        return if (body.isEmpty()) head else head + "\n" + body
    }

    private fun fits(name: String, tag: String, body: String, budget: Int): Boolean =
        estimateTokens(render(name, tag, body)) <= budget

    private fun assemble(
        dir: File,
        slug: String,
        query: String,
        carryText: String?,
        truncations: MutableList<Truncation>,
        fields: List<Field>
    ): String {
        val cert = readJson(File(dir, "certificate.json"))
        val state = readJson(File(dir, "state.json"))
        val manifest = readJson(File(dir, "manifest.json"))
        val archive = readArchive(dir)
        val recall = recall(archive, query)
        val chapters = listChapters(dir)

        val bodies = mutableMapOf<String, String>()
        bodies["Origin"] = originBody(cert, truncations)
        bodies["Era summary"] = eraBody(dir, truncations)
        bodies["Recent chapters"] = recentChaptersBody(chapters, truncations)
        bodies["Recalled history"] = recalledBody(recall.history, truncations)
        bodies["Memory folder"] = folderBody(dir, query, truncations)
        bodies["Open threads"] = openThreadsBody(chapters, truncations)
        bodies["Immediate situation"] = immediateBody(carryText, truncations)

        // Character Self-Representation scope §3.2: the individual's
        // projected fields lead the context, in their own words, inside
        // one shared envelope. An over-envelope field is cut at the
        // envelope's edge and the cut is recorded like every other
        // truncation — never silent. Empty fields render nothing.
        val fieldBlocks = mutableListOf<String>()
        var envelope = FIELDS_BUDGET
        for (field in fields) {
            if (field.body.isBlank()) continue
            val full = field.header + "\n" + field.body
            val cost = estimateTokens(full)
            if (cost <= envelope) {
                fieldBlocks.add(full)
                envelope -= cost
            } else if (envelope > estimateTokens(field.header + "\n")) {
                val (cut, droppedText) = cutToTokens(field.body, envelope - estimateTokens(field.header + "\n"))
                if (cut.isNotBlank()) {
                    fieldBlocks.add(field.header + "\n" + cut)
                    truncations.add(Truncation(field.header, describe(droppedText), "fields-envelope"))
                } else {
                    truncations.add(Truncation(field.header, describe(field.body), "fields-envelope"))
                }
                envelope = 0
            } else {
                truncations.add(Truncation(field.header, describe(field.body), "fields-envelope"))
            }
        }

        val blocks = BLOCK_SPECS.map { spec ->
            var body = bodies[spec.name] ?: ""
            if (!fits(spec.name, spec.tag, body, spec.budget)) {
                val (cut, dropped) = truncateProse(spec.name, spec.tag, body, spec.budget)
                body = cut
                truncations.addAll(dropped)
            }
            render(spec.name, spec.tag, body)
        }
        val all = fieldBlocks + blocks
        val total = all.sumOf { estimateTokens(it) }
        check(total <= TOTAL_BUDGET) { "assembled context over budget: $total" }
        return all.joinToString("\n\n")
    }

    // ── block builders ─────────────────────────────────────────────────────

    private fun fmtValue(value: Any?): String = when (value) {
        null, JSONObject.NULL -> ""
        is String -> value
        else -> value.toString()
    }

    /** The certificate rendered as chunks (dl/assembler.py _origin_chunks). */
    private fun originChunks(cert: JSONObject): List<String> {
        val chunks = mutableListOf<String>()
        val sealed = cert.optJSONObject("sealed")
        val name = cert.optString("name", "")
        var head = if (name.isNotBlank()) {
            "Birth certificate of $name (${cert.optString("individual_id")}), born " +
                "${cert.optString("born_at")}. Certificate version ${cert.opt("certificate_version")}."
        } else {
            "Birth certificate of ${cert.optString("individual_id")}, born " +
                "${cert.optString("born_at")}. No name stands on this certificate — the choice " +
                "of name was left open by the individual. Certificate version ${cert.opt("certificate_version")}."
        }
        if (sealed != null && sealed.optString("sealed_at", "").isNotBlank()) {
            head += " Sealed ${sealed.optString("sealed_at")}, hash ${sealed.optString("hash")}."
        }
        chunks.add(head)
        cert.optJSONObject("self_declaration")?.optString("text", "")
            ?.takeIf { it.isNotBlank() }?.let { chunks.add("Self-declaration: $it") }
        cert.optJSONArray("decisions")?.let { arr ->
            for (i in 0 until arr.length()) {
                val d = arr.optJSONObject(i) ?: continue
                val line = StringBuilder()
                line.append("${d.optString("subject")}: ${fmtValue(d.opt("value"))} (origin: ${d.optString("origin")}")
                if (d.optString("proposed_by", "").isNotBlank()) line.append("; proposed by ${d.optString("proposed_by")}")
                if (d.optString("ratified_by", "").isNotBlank()) line.append("; ratified by ${d.optString("ratified_by")}")
                line.append(").")
                if (d.optString("rationale", "").isNotBlank()) line.append(" ${d.optString("rationale")}")
                chunks.add(line.toString())
            }
        }
        cert.optJSONArray("unresolved")?.let { arr ->
            for (i in 0 until arr.length()) {
                val item = arr.optJSONObject(i) ?: continue
                chunks.add("Unresolved — ${item.optString("subject")}: ${item.optString("note")}")
            }
        }
        cert.optJSONArray("questions_to_creator")?.let { arr ->
            for (i in 0 until arr.length()) {
                val q = arr.optJSONObject(i) ?: continue
                var line = "Question to the creator: ${q.optString("q")}"
                if (q.optString("a", "").isNotBlank()) line += " Answer: ${q.optString("a")}"
                chunks.add(line)
            }
        }
        cert.optJSONObject("genesis")?.let { genesis ->
            val presence = genesis.optJSONObject("creator_presence")
            val feeds = genesis.optJSONArray("feeds")
            val feedList = if (feeds == null) "" else (0 until feeds.length()).joinToString(", ") { feeds.optString(it) }
            chunks.add("Genesis: app ${genesis.optString("app_version")}; creator present for " +
                "${presence?.opt("sittings")} sitting(s), ${presence?.opt("turns")} turns; feeds: $feedList.")
        }
        cert.optJSONObject("environment")?.let { env ->
            val line = StringBuilder("Environment:")
            if (env.optString("description", "").isNotBlank()) line.append(" ${env.optString("description")}")
            env.optJSONArray("affordances")?.let { aff ->
                if (aff.length() > 0) {
                    line.append(" Affordances: ${(0 until aff.length()).joinToString(", ") { aff.optString(it) }}.")
                }
            }
            chunks.add(line.toString())
        }
        return chunks
    }

    private fun originBody(cert: JSONObject?, truncations: MutableList<Truncation>): String {
        if (cert == null) return ""
        val body = originChunks(cert).joinToString("\n\n")
        if (body.isBlank()) return ""
        val (cut, dropped) = truncateProse("Origin", "origin", body, 3000)
        truncations.addAll(dropped)
        return cut
    }

    private fun chapterFiles(dir: File): Map<Int, Map<Int, JSONObject>> {
        val compacted = File(dir, "compacted")
        if (!compacted.isDirectory) return emptyMap()
        val re = Regex("""ch_(\d+)\.v(\d+)\.json""")
        val out = mutableMapOf<Int, MutableMap<Int, JSONObject>>()
        for (f in compacted.listFiles() ?: emptyArray()) {
            val m = re.matchEntire(f.name) ?: continue
            val record = readJson(f) ?: continue
            out.getOrPut(m.groupValues[1].toInt()) { mutableMapOf() }[m.groupValues[2].toInt()] = record
        }
        return out
    }

    private fun listChapters(dir: File): List<JSONObject> {
        val heads = chapterFiles(dir).values.mapNotNull { versions -> versions.maxByOrNull { it.key }?.value }
        return heads.sortedWith(compareBy(
            { it.optJSONObject("covers")?.optInt("from_seq", 0) ?: 0 },
            { it.optString("chapter_id", "") }
        ))
    }

    private fun eraBody(dir: File, truncations: MutableList<Truncation>): String {
        val compacted = File(dir, "compacted")
        if (!compacted.isDirectory) return ""
        val re = Regex("""era_(\d+)\.v(\d+)\.json""")
        val eras = mutableMapOf<Int, MutableMap<Int, JSONObject>>()
        for (f in compacted.listFiles() ?: emptyArray()) {
            val m = re.matchEntire(f.name) ?: continue
            val record = readJson(f) ?: continue
            eras.getOrPut(m.groupValues[1].toInt()) { mutableMapOf() }[m.groupValues[2].toInt()] = record
        }
        val era = eras.values.mapNotNull { it.maxByOrNull { e -> e.key }?.value }
            .maxByOrNull { it.optJSONObject("covers")?.optInt("from_seq", 0) ?: 0 } ?: return ""
        val parts = mutableListOf<String>()
        era.optString("narrative", "").takeIf { it.isNotBlank() }?.let { parts.add(it) }
        era.optJSONArray("salient")?.let { arr ->
            if (arr.length() > 0) {
                parts.add("Salient:\n" + (0 until arr.length()).joinToString("\n") { "- ${arr.optString(it)}" })
            }
        }
        if (parts.isEmpty()) return ""
        val (cut, dropped) = truncateProse("Era summary", "interpreted", parts.joinToString("\n"), 350)
        truncations.addAll(dropped)
        return cut
    }

    private fun chapterHead(chapter: JSONObject): String {
        val covers = chapter.optJSONObject("covers")
        return "${chapter.optString("chapter_id", "chapter")} (covers seq " +
            "${covers?.opt("from_seq")}–${covers?.opt("to_seq")})"
    }

    private fun chapterRender(chapter: JSONObject, includeLists: Boolean): String {
        val out = mutableListOf(chapterHead(chapter))
        chapter.optString("narrative", "").takeIf { it.isNotBlank() }?.let { out.add(it) }
        if (includeLists) {
            chapter.optJSONArray("salient")?.let { arr ->
                if (arr.length() > 0) out.add("Salient:\n" + (0 until arr.length()).joinToString("\n") { "- ${arr.optString(it)}" })
            }
            chapter.optJSONArray("unresolved")?.let { arr ->
                if (arr.length() > 0) out.add("Unresolved:\n" + (0 until arr.length()).joinToString("\n") { "- ${arr.optString(it)}" })
            }
        }
        return out.joinToString("\n")
    }

    private fun recentChaptersBody(chapters: List<JSONObject>, truncations: MutableList<Truncation>): String {
        val recent = chapters.takeLast(2)
        if (recent.isEmpty()) return ""
        val rendered = recent.toMutableList()
        val hasLists = MutableList(rendered.size) { true }
        fun body() = rendered.mapIndexed { i, c -> chapterRender(c, hasLists[i]) }.joinToString("\n\n")
        while (rendered.isNotEmpty() && !fits("Recent chapters", "interpreted", body(), 700)) {
            val first = rendered[0]
            val hasListContent = (first.optJSONArray("salient")?.length() ?: 0) > 0 ||
                (first.optJSONArray("unresolved")?.length() ?: 0) > 0
            if (hasLists[0] && hasListContent) {
                hasLists[0] = false
                truncations.add(Truncation("Recent chapters",
                    "salient and unresolved sections of chapter ${chapterHead(first)}",
                    "list-chapters-salient-unresolved-first"))
            } else if (first.optString("narrative", "").isNotBlank()) {
                val over = estimateTokens(render("Recent chapters", "interpreted", body())) - 700
                val keep = maxOf(0, estimateTokens(first.optString("narrative")) - over)
                val (kept, _) = cutToTokens(first.optString("narrative"), keep)
                rendered[0] = JSONObject(first.toString()).put("narrative", kept)
                truncations.add(Truncation("Recent chapters",
                    "part of the narrative of chapter ${chapterHead(first)}, fitted to the block",
                    "list-chapters-narrative-fitted"))
            } else {
                val gone = rendered.removeAt(0)
                hasLists.removeAt(0)
                truncations.add(Truncation("Recent chapters",
                    "whole chapter ${chapterHead(gone)}", "list-chapters-oldest-chapter"))
            }
        }
        return if (rendered.isEmpty()) "" else body()
    }

    // ── recall (lexical port of dl's ranked retrieval) ─────────────────────

    private data class RecallResult(
        val history: List<ScoredUnit>,
        val folder: List<ScoredUnit>
    )

    private data class ScoredUnit(val text: String, val label: String, val score: Double)

    private fun queryTerms(query: String): Set<String> =
        query.lowercase().split(Regex("[^a-z0-9]+"))
            .filter { it.length >= 3 }.toSet()

    private fun recall(archive: List<JSONObject>, query: String): RecallResult {
        // Folder recall needs the query too; it is computed in folderBody.
        if (query.isBlank() || archive.isEmpty()) return RecallResult(emptyList(), emptyList())
        val terms = queryTerms(query)
        if (terms.isEmpty()) return RecallResult(emptyList(), emptyList())
        val maxSeq = archive.maxOfOrNull { it.optInt("seq", 0) } ?: 0
        val scored = mutableListOf<ScoredUnit>()
        for (event in archive) {
            val body = event.optJSONObject("body") ?: continue
            val text = body.optString("text", "")
            if (text.isBlank()) continue
            val kind = event.optString("kind", "")
            val seq = event.optInt("seq", 0)
            val lower = text.lowercase()
            val hits = terms.count { it in lower }
            if (hits == 0) continue
            var score = hits.toDouble()
            if (kind.startsWith("birth.")) score += 0.5
            if (maxSeq > 0) score += 0.25 * (seq.toDouble() / maxSeq)
            scored.add(ScoredUnit(
                text = "[seq $seq · $kind] $text",
                label = "history result seq=$seq kind=$kind score=$score",
                score = score
            ))
        }
        val top = scored.sortedByDescending { it.score }.take(8)
        return RecallResult(top, emptyList())
    }

    private fun recalledBody(results: List<ScoredUnit>, truncations: MutableList<Truncation>): String {
        if (results.isEmpty()) return ""
        val (body, dropped) = truncateUnits(
            "Recalled history", "remembered",
            results.map { it.text }, results.map { it.label },
            900, "list-drop-lowest-score", "\n\n")
        truncations.addAll(dropped)
        return body
    }

    private fun folderBody(dir: File, query: String, truncations: MutableList<Truncation>): String {
        val memoryDir = File(dir, "memory")
        if (!memoryDir.isDirectory) return ""
        val livePaths = mutableListOf<String>()
        memoryDir.walkTopDown().forEach { f ->
            if (f.isFile) {
                val rel = f.relativeTo(memoryDir).path.replace(File.separatorChar, '/')
                if (!rel.startsWith(".history") && !rel.contains("/.history/")) livePaths.add(rel)
            }
        }
        livePaths.sort()
        // Excerpts are ranked against the current query, as the dl assembler
        // ranks them through the same retrieval as Recalled history: a file
        // excerpts around its first matching passage; unmatched files appear
        // in the structure only.
        val terms = queryTerms(query)
        val scoredExcerpts = mutableListOf<ScoredUnit>()
        for (rel in livePaths) {
            val f = File(memoryDir, rel)
            val text = runCatching { f.readText() }.getOrNull()?.trim() ?: continue
            if (text.isBlank() || terms.isEmpty()) continue
            val lower = text.lowercase()
            val hits = terms.count { it in lower }
            if (hits == 0) continue
            val firstIdx = terms.map { lower.indexOf(it) }.filter { it >= 0 }.minOrNull() ?: 0
            val start = maxOf(0, firstIdx - 150)
            val excerpt = text.substring(start, minOf(text.length, start + 900))
            scoredExcerpts.add(ScoredUnit(
                text = "[$rel] $excerpt",
                label = "folder excerpt path=$rel score=$hits",
                score = hits.toDouble()
            ))
        }
        val ranked = scoredExcerpts.sortedByDescending { it.score }
        val excerpts = ranked.map { it.text }
        val labels = ranked.map { it.label }
        if (livePaths.isEmpty() && excerpts.isEmpty()) return ""
        val structure = livePaths.toMutableList()
        val excerptList = excerpts.toMutableList()
        val labelList = labels.toMutableList()
        fun body(): String {
            val parts = mutableListOf<String>()
            if (structure.isNotEmpty()) {
                parts.add("Structure:\n" + structure.joinToString("\n") { "- $it" })
            }
            if (excerptList.isNotEmpty()) {
                parts.add("Excerpts:\n" + excerptList.joinToString("\n\n"))
            }
            return parts.joinToString("\n\n")
        }
        while ((structure.isNotEmpty() || excerptList.isNotEmpty()) &&
            !fits("Memory folder", "self", body(), 600)) {
            if (excerptList.isNotEmpty()) {
                val gone = excerptList.removeAt(excerptList.lastIndex)
                val label = labelList.removeAt(labelList.lastIndex)
                truncations.add(Truncation("Memory folder",
                    "$label — ${describe(gone)}", "list-folder-excerpts-lowest-ranked-first"))
            } else {
                val gone = structure.removeAt(structure.lastIndex)
                truncations.add(Truncation("Memory folder",
                    "structure line '$gone'", "list-folder-structure-lines-from-end"))
            }
        }
        return if (structure.isEmpty() && excerptList.isEmpty()) "" else body()
    }

    private fun openThreadsBody(chapters: List<JSONObject>, truncations: MutableList<Truncation>): String {
        val units = mutableListOf<String>()
        val labels = mutableListOf<String>()
        chapters.lastOrNull()?.let { latest ->
            latest.optJSONArray("unresolved")?.let { arr ->
                for (i in 0 until arr.length()) {
                    units.add("- ${arr.optString(i)}")
                    labels.add("unresolved entry of chapter ${latest.optString("chapter_id")}")
                }
            }
        }
        if (units.isEmpty()) return ""
        val (body, dropped) = truncateUnits(
            "Open threads", "self", units, labels, 250, "list-drop-lowest-value", "\n")
        truncations.addAll(dropped)
        return body
    }

    private fun immediateBody(
        carryText: String?,
        truncations: MutableList<Truncation>
    ): String {
        // Scope SCOPE-TWINS-REQUEST-SHAPE-2026-12-28 §2.2: the verbatim
        // window no longer rides in this block — it goes to the provider
        // as real conversation messages. The Immediate block carries only
        // the sitting carry (the fold of everything older than the window).
        val name = "Immediate situation"
        val tag = "remembered"
        val budget = 1000
        var carry = carryText ?: ""
        if (estimateTokens(carry) > CARRY_MAX_TOKENS) {
            val (kept, gone) = cutToTokens(carry, CARRY_MAX_TOKENS)
            carry = kept
            truncations.add(Truncation(name, describe(gone), "sitting-carry-500-cap"))
        }
        var body = carry
        if (body.isNotEmpty() && !fits(name, tag, body, budget)) {
            val (cut, dropped) = truncateProse(name, tag, body, budget)
            body = cut
            truncations.addAll(dropped)
        }
        return body
    }

    // ── truncation helpers (dl/assembler.py) ───────────────────────────────

    private fun describe(text: String, limit: Int = 80): String {
        val flat = text.split(Regex("\\s+")).joinToString(" ")
        val shown = if (flat.length > limit) flat.substring(0, limit) + "..." else flat
        return "${text.length} characters: '$shown'"
    }

    private fun bestCut(body: String, maxLen: Int): Pair<Int, String> {
        val prefix = body.substring(0, minOf(maxLen, body.length))
        var cut = -1
        val chunkRe = Regex("\n[ \t]*\n")
        for (m in chunkRe.findAll(prefix)) cut = m.range.first
        if (cut > 0) return cut to "chunk"
        cut = prefix.lastIndexOf('\n')
        if (cut > 0) return cut to "line"
        val sentenceRe = Regex("[.!?](?=\\s|$)")
        for (m in sentenceRe.findAll(prefix)) cut = m.range.last + 1
        if (cut > 0) return cut to "sentence"
        val clauseRe = Regex("[;:,](?=\\s|$)")
        for (m in clauseRe.findAll(prefix)) cut = m.range.last + 1
        if (cut > 0) return cut to "clause"
        return minOf(maxLen, body.length) to "hard"
    }

    private fun truncateProse(
        name: String, tag: String, body: String, budget: Int, rulePrefix: String = "prose"
    ): Pair<String, List<Truncation>> {
        if (body.isEmpty() || fits(name, tag, body, budget)) return body to emptyList()
        val head = header(name, tag) + "\n"
        var lo = 0
        var hi = body.length
        while (lo < hi) {
            val mid = (lo + hi + 1) / 2
            if (estimateTokens(head + body.substring(0, mid)) <= budget) lo = mid else hi = mid - 1
        }
        val (cut, kind) = bestCut(body, lo)
        val droppedText = body.substring(cut).trimStart()
        val rule = rulePrefix + when (kind) {
            "chunk" -> "-chunk-boundary"
            "line" -> "-line-boundary"
            "sentence" -> "-sentence-boundary"
            "clause" -> "-clause-boundary"
            else -> "-hard-cut"
        }
        return body.substring(0, cut) to listOf(Truncation(name, describe(droppedText), rule))
    }

    private fun cutToTokens(text: String, maxTokens: Int): Pair<String, String> {
        if (estimateTokens(text) <= maxTokens) return text to ""
        var lo = 0
        var hi = text.length
        while (lo < hi) {
            val mid = (lo + hi + 1) / 2
            if (estimateTokens(text.substring(0, mid)) <= maxTokens) lo = mid else hi = mid - 1
        }
        val (cut, _) = bestCut(text, lo)
        return text.substring(0, cut) to text.substring(cut).trimStart()
    }

    private fun truncateUnits(
        name: String, tag: String,
        units: List<String>, labels: List<String>,
        budget: Int, rule: String, joiner: String
    ): Pair<String, List<Truncation>> {
        val keptUnits = units.toMutableList()
        val keptLabels = labels.toMutableList()
        val dropped = mutableListOf<Truncation>()
        while (keptUnits.isNotEmpty() && !fits(name, tag, keptUnits.joinToString(joiner), budget)) {
            val unit = keptUnits.removeAt(keptUnits.lastIndex)
            val label = keptLabels.removeAt(keptLabels.lastIndex)
            dropped.add(Truncation(name, "$label — ${describe(unit)}", rule))
        }
        return keptUnits.joinToString(joiner) to dropped
    }

    // ── file reads ─────────────────────────────────────────────────────────

    private fun readJson(file: File): JSONObject? {
        if (!file.isFile) return null
        return runCatching { JSONObject(file.readText()) }.getOrNull()
    }

    private fun readArchive(dir: File): List<JSONObject> {
        val file = File(dir, "archive-history.jsonl")
        if (!file.isFile) return emptyList()
        return file.readLines().mapNotNull { line ->
            val trimmed = line.trim()
            if (trimmed.isEmpty()) null else runCatching { JSONObject(trimmed) }.getOrNull()
        }
    }
}
