package com.xhyyxl.paperbutterfly.digitallife

import android.content.Context
import android.content.res.AssetManager
import androidx.room.withTransaction
import com.chaquo.python.android.AndroidPlatform
import com.chaquo.python.Python
import com.xhyyxl.paperbutterfly.BuildConfig
import com.xhyyxl.paperbutterfly.PaperButterflyApplication
import com.xhyyxl.paperbutterfly.data.entity.CharacterProfileEntity
import com.xhyyxl.paperbutterfly.data.entity.ConversationEntity
import com.xhyyxl.paperbutterfly.data.entity.ModelProfileEntity
import com.xhyyxl.paperbutterfly.data.entity.ProviderProfileEntity
import com.xhyyxl.paperbutterfly.data.entity.TurnEventEntity
import com.xhyyxl.paperbutterfly.domain.AgentMessagePayload
import com.xhyyxl.paperbutterfly.domain.UserAttachmentPayload
import com.xhyyxl.paperbutterfly.domain.UserMessagePayload
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.launch
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import kotlinx.coroutines.withContext
import java.util.concurrent.ConcurrentHashMap
import kotlinx.serialization.encodeToString
import kotlinx.serialization.json.Json
import org.json.JSONArray
import org.json.JSONObject
import java.io.File
import java.time.Instant

object DigitalLifeIds {
    const val JUNIE = "ind_198219f93dcf"
    const val ROWAN = "ind_164b3e9228f1"
    const val NVIDIA_PROVIDER = "myguy-nvidia"
    const val GEMINI_PROVIDER = "myguy-gemini"
    const val JUNIE_MODEL = "myguy-model-junie"
    const val ROWAN_MODEL = "myguy-model-rowan"

    fun slot(individualId: String): String? = when (individualId) {
        JUNIE -> "junie"
        ROWAN -> "rowan"
        else -> null
    }

    fun isIndividual(individualId: String?): Boolean = slot(individualId.orEmpty()) != null
}

object DigitalLifeRuntime {
    private const val ASSET_ROOT = "digital-life"
    private val sessionScope = CoroutineScope(SupervisorJob() + Dispatchers.IO)
    private val sessionMutex = Mutex()
    private val desiredSittings = ConcurrentHashMap<String, Boolean>()
    private val json = Json { ignoreUnknownKeys = true }

    suspend fun initialize(app: PaperButterflyApplication) = withContext(Dispatchers.IO) {
        if (!Python.isStarted()) Python.start(AndroidPlatform(app))
        val work = File(app.filesDir, "digital-life").apply { mkdirs() }
        val assets = File(app.filesDir, "digital-life-assets").apply { mkdirs() }
        copyAssetTree(app.assets, ASSET_ROOT, assets)
        val module = Python.getInstance().getModule("myguy_bridge")
        module.callAttr(
            "initialize", work.absolutePath, assets.absolutePath,
            BuildConfig.MYGUY_NVIDIA_API_KEY, BuildConfig.MYGUY_GEMINI_API_KEY
        )
        seedPaperButterfly(app)
        DigitalLifeScheduler.scheduleNext(app)
    }

    private suspend fun seedPaperButterfly(app: PaperButterflyApplication) {
        val providers = listOf(
            ProviderProfileEntity(
                id = DigitalLifeIds.NVIDIA_PROVIDER,
                name = "NVIDIA · Junie",
                providerType = "openai_compatible",
                baseUrl = "https://integrate.api.nvidia.com/v1"
            ),
            ProviderProfileEntity(
                id = DigitalLifeIds.GEMINI_PROVIDER,
                name = "Google · Rowan",
                providerType = "openai_compatible",
                baseUrl = "https://generativelanguage.googleapis.com/v1beta/openai"
            )
        )
        for (provider in providers) {
            if (app.providerRepository.getProviderById(provider.id) == null) {
                app.providerRepository.insertProvider(provider)
            }
        }
        if (!BuildConfig.MYGUY_NVIDIA_API_KEY.isNullOrBlank()) {
            app.apiKeyStore.setApiKey(DigitalLifeIds.NVIDIA_PROVIDER, BuildConfig.MYGUY_NVIDIA_API_KEY)
        }
        if (!BuildConfig.MYGUY_GEMINI_API_KEY.isNullOrBlank()) {
            app.apiKeyStore.setApiKey(DigitalLifeIds.GEMINI_PROVIDER, BuildConfig.MYGUY_GEMINI_API_KEY)
        }

        val streamingVision = ModelProfileEntity.CAPABILITY_TEXT_ONLY or
            ModelProfileEntity.CAPABILITY_STREAMING or ModelProfileEntity.CAPABILITY_VISION
        val models = listOf(
            ModelProfileEntity(
                id = DigitalLifeIds.JUNIE_MODEL,
                providerId = DigitalLifeIds.NVIDIA_PROVIDER,
                displayName = "Qwen4 35B A3B",
                modelIdentifier = "qwen/qwen4-35b-a3b",
                capabilities = streamingVision,
                maximumOutputTokens = 1024,
                contextWindowTokens = null
            ),
            ModelProfileEntity(
                id = DigitalLifeIds.ROWAN_MODEL,
                providerId = DigitalLifeIds.GEMINI_PROVIDER,
                displayName = "Gemini 3.5 Flash Lite",
                modelIdentifier = "gemini-3.5-flash-lite",
                capabilities = streamingVision,
                maximumOutputTokens = 1024,
                contextWindowTokens = null
            )
        )
        for (model in models) {
            if (app.modelRepository.getModelById(model.id) == null) app.modelRepository.insertModel(model)
        }

        val people = listOf(
            Triple(DigitalLifeIds.JUNIE, "Junie", DigitalLifeIds.JUNIE_MODEL),
            Triple(DigitalLifeIds.ROWAN, "Rowan", DigitalLifeIds.ROWAN_MODEL)
        )
        for ((id, label, modelId) in people) {
            if (app.conversationRepository.getCharacterFlow(id).first() == null) {
                app.conversationRepository.insertCharacter(
                    CharacterProfileEntity(
                        id = id,
                        name = label,
                        setting = "Digital Life individual. The sealed birth certificate, append-only history, and personal memory folder are authoritative.",
                        greeting = "",
                        scene = "",
                        modelProfileId = modelId
                    )
                )
            }
            if (app.conversationRepository.getConversationById(id) == null) {
                app.conversationRepository.insertConversation(
                    ConversationEntity(
                        id = id, title = label, modelProfileId = modelId,
                        characterId = id
                    )
                )
            }
            importHistory(app, id, if (id == DigitalLifeIds.JUNIE) "junie" else "rowan")
        }
    }

    private suspend fun importHistory(app: PaperButterflyApplication, id: String, slot: String) {
        val dao = app.database.turnEventDao()
        app.database.withTransaction {
            if (dao.events(id).isNotEmpty()) return@withTransaction
            val work = File(app.filesDir, "digital-life").absolutePath
            val rows = JSONArray(Python.getInstance().getModule("myguy_bridge")
                .callAttr("chat_history", work, slot).toString())
            var seq = 1L
            var lastUserId: String? = null
            for (index in 0 until rows.length()) {
                val row = rows.getJSONObject(index)
                val eventId = "dl-" + row.getString("id")
                val actor = row.optString("actor")
                val text = row.optString("text")
                val createdAt = runCatching { Instant.parse(row.getString("at")).toEpochMilli() }
                    .getOrDefault(System.currentTimeMillis())
                if (actor == "creator") {
                    lastUserId = eventId
                    dao.insert(TurnEventEntity(
                        id = eventId, conversationId = id, seq = seq++,
                        kindRawValue = "userMessage",
                        payloadJson = json.encodeToString(UserMessagePayload(text, clientRequestId = eventId)),
                        createdAt = createdAt
                    ))
                    val attachments = row.optJSONArray("attachments") ?: JSONArray()
                    for (a in 0 until attachments.length()) {
                        val attachment = attachments.getJSONObject(a)
                        val stored = attachment.optString("stored")
                        val homeRoot = File(
                            File(app.filesDir, "digital-life"),
                            if (slot == "junie") "home-a" else "home-b"
                        )
                        val file = File(homeRoot, stored)
                        if (!file.isFile) continue
                        val payload = UserAttachmentPayload(
                            id = "dl-att-${row.getString("id")}-$a",
                            fileURL = file.absolutePath,
                            mimeType = attachment.optString("mime", "application/octet-stream")
                        )
                        dao.insert(TurnEventEntity(
                            id = payload.id, conversationId = id, seq = seq++,
                            kindRawValue = "userAttachment",
                            payloadJson = json.encodeToString(payload),
                            createdAt = createdAt
                        ))
                    }
                } else if (actor == "individual") {
                    dao.insert(TurnEventEntity(
                        id = eventId, conversationId = id, seq = seq++,
                        kindRawValue = "agentMessage",
                        payloadJson = json.encodeToString(
                            AgentMessagePayload(
                                text = text,
                                modelIdentifier = row.optString("model_identifier").takeIf { it.isNotBlank() },
                                clientRequestId = eventId,
                                parentMessageId = lastUserId
                            )
                        ),
                        createdAt = createdAt
                    ))
                }
            }
        }
    }

    suspend fun runAction(context: Context, action: String, slot: String? = null, payload: String? = null): JSONObject =
        withContext(Dispatchers.IO) {
            val work = File(context.filesDir, "digital-life").absolutePath
            val module = Python.getInstance().getModule("myguy_bridge")
            val result = module.callAttr(
                "run_action", work, action, slot, payload
            ).toString()
            if (action in setOf("leave", "pause", "resume", "table", "restore")) {
                DigitalLifeScheduler.scheduleNext(context)
            }
            JSONObject(result)
        }

    fun requestOpenSitting(context: Context, slot: String, onError: (String) -> Unit = {}) {
        if (desiredSittings.put(slot, true) == true) return
        sessionScope.launch {
            sessionMutex.withLock {
                if (desiredSittings[slot] != true) return@withLock
                runCatching { openSitting(context, slot) }
                    .onFailure {
                        desiredSittings[slot] = false
                        onError(it.message ?: "Unable to open the sitting.")
                    }
            }
        }
    }

    fun requestCloseSitting(context: Context, slot: String, onError: (String) -> Unit = {}) {
        if (desiredSittings.put(slot, false) != true) return
        sessionScope.launch {
            sessionMutex.withLock {
                if (desiredSittings[slot] != false) return@withLock
                runCatching { closeSitting(context, slot) }
                    .onFailure { onError(it.message ?: "Unable to close the sitting.") }
            }
        }
    }

    suspend fun openSitting(context: Context, slot: String) = withContext(Dispatchers.IO) {
        val work = File(context.filesDir, "digital-life").absolutePath
        Python.getInstance().getModule("myguy_bridge").callAttr("open_sitting", work, slot)
        Python.getInstance().getModule("myguy_bridge").callAttr("run_action", work, "refresh", null, null)
        DigitalLifeScheduler.scheduleNext(context)
    }

    suspend fun closeSitting(context: Context, slot: String) = withContext(Dispatchers.IO) {
        val work = File(context.filesDir, "digital-life").absolutePath
        Python.getInstance().getModule("myguy_bridge").callAttr("close_sitting", work, slot)
        DigitalLifeScheduler.scheduleNext(context)
    }

    suspend fun prepareTurn(context: Context, slot: String, text: String, attachmentsJson: String): JSONObject =
        withContext(Dispatchers.IO) {
            val work = File(context.filesDir, "digital-life").absolutePath
            JSONObject(Python.getInstance().getModule("myguy_bridge")
                .callAttr("prepare_turn", work, slot, text, attachmentsJson).toString())
        }

    suspend fun commitTurn(context: Context, slot: String, reply: String, inputTokens: Int, outputTokens: Int) =
        withContext(Dispatchers.IO) {
            val work = File(context.filesDir, "digital-life").absolutePath
            Python.getInstance().getModule("myguy_bridge")
                .callAttr("commit_turn", work, slot, reply, inputTokens, outputTokens)
        }

    suspend fun recordFailure(context: Context, slot: String, reason: String) = withContext(Dispatchers.IO) {
        val work = File(context.filesDir, "digital-life").absolutePath
        Python.getInstance().getModule("myguy_bridge").callAttr("record_turn_failure", work, slot, reason)
    }

    suspend fun abortTurn(context: Context, slot: String) = withContext(Dispatchers.IO) {
        val work = File(context.filesDir, "digital-life").absolutePath
        Python.getInstance().getModule("myguy_bridge").callAttr("abort_turn", work, slot)
    }

    suspend fun waitForPace(context: Context, slot: String) = withContext(Dispatchers.IO) {
        Python.getInstance().getModule("myguy_bridge").callAttr("wait_native_pace", slot)
    }

    suspend fun markPaceEnd(context: Context, slot: String) = withContext(Dispatchers.IO) {
        Python.getInstance().getModule("myguy_bridge").callAttr("mark_native_pace_end", slot)
    }

    suspend fun setPause(context: Context, slot: String, attempt: Int) = withContext(Dispatchers.IO) {
        val work = File(context.filesDir, "digital-life").absolutePath
        Python.getInstance().getModule("myguy_bridge").callAttr("set_pause", work, slot, attempt, 10)
    }

    suspend fun clearPause(context: Context, slot: String) = withContext(Dispatchers.IO) {
        val work = File(context.filesDir, "digital-life").absolutePath
        Python.getInstance().getModule("myguy_bridge").callAttr("clear_pause", work, slot)
    }

    suspend fun uiState(context: Context): JSONObject = withContext(Dispatchers.IO) {
        val work = File(context.filesDir, "digital-life").absolutePath
        val text = Python.getInstance().getModule("myguy_bridge").callAttr("current_ui_state", work).toString()
        JSONObject(text)
    }

    private fun copyAssetTree(assets: AssetManager, path: String, destination: File) {
        val children = assets.list(path).orEmpty()
        if (children.isNotEmpty()) {
            destination.mkdirs()
            for (child in children) copyAssetTree(assets, "$path/$child", File(destination, child))
        } else {
            destination.parentFile?.mkdirs()
            try {
                assets.open(path).use { input ->
                    destination.parentFile?.mkdirs()
                    destination.outputStream().use { output -> input.copyTo(output) }
                }
            } catch (_: java.io.IOException) {
                destination.mkdirs()
            }
        }
    }
}
