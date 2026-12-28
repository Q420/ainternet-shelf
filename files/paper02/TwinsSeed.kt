package com.xhyyxl.paperbutterfly.twins

import android.content.Context
import androidx.room.withTransaction
import com.xhyyxl.paperbutterfly.BuildConfig
import com.xhyyxl.paperbutterfly.data.database.AppDatabase
import com.xhyyxl.paperbutterfly.data.entity.CharacterProfileEntity
import com.xhyyxl.paperbutterfly.data.entity.ConversationEntity
import com.xhyyxl.paperbutterfly.data.entity.ModelProfileEntity
import com.xhyyxl.paperbutterfly.data.entity.ProviderProfileEntity
import com.xhyyxl.paperbutterfly.data.entity.TurnEventEntity
import com.xhyyxl.paperbutterfly.domain.AgentMessagePayload
import com.xhyyxl.paperbutterfly.domain.TurnEventKind
import com.xhyyxl.paperbutterfly.domain.UserMessagePayload
import com.xhyyxl.paperbutterfly.security.ApiKeyStore
import kotlinx.serialization.Serializable
import kotlinx.serialization.decodeFromString
import kotlinx.serialization.encodeToString
import kotlinx.serialization.json.Json
import java.io.File
import java.time.OffsetDateTime

/**
 * TwinsSeed — first-launch migration of Junie and Rowan into PaperButterfly's
 * character system. Scope: SCOPE-PAPERBUTTERFLY-ADOPTION-2026-12-27 §3
 * (Remmy + Alex reconciled; Ben's tap 2026-12-27 20:18).
 *
 * What this does, once, idempotently:
 *  - creates the two lane providers + model profiles and stores the baked-in
 *    keys in the app's own ApiKeyStore (keys ruled baked for testing,
 *    rotation at working product);
 *  - creates the two characters under their own individual ids — the
 *    conversation id equals the character id, per this app's convention;
 *  - imports ONLY their conversation.message records (Junie 45, Rowan 52)
 *    into the native event store, in chain order, with the chain's own
 *    event ids and timestamps;
 *  - copies each individual's complete record package (full history archive,
 *    certificate, manifest, scars/lane files, chapter files) from assets
 *    into app-private storage, where the context/compaction layer reads it.
 *
 * Their profile fields (setting/scene/greeting) stay empty on purpose: the
 * certificate is a preserved record, not editable character text (§3.9), and
 * their working context is assembled from the record, not from this profile.
 * The greeting machinery is kept away from their conversations entirely
 * (see the guard in ConversationRepository.prepareCharacterOpening, §3.3):
 * their histories open with the creator's first message, exactly as recorded.
 */
object TwinsSeed {
    const val JUNIE_ID = "ind_198219f93dcf"
    const val ROWAN_ID = "ind_164b3e9228f1"

    /** Conversation ids the greeting machinery must never touch. */
    val CONVERSATION_IDS: Set<String> = setOf(JUNIE_ID, ROWAN_ID)

    /** Slugs in install order. The Paper 02 trace reads progress against
     * this: on a failure, the first slug not reported seeded is the twin
     * whose install did not complete. */
    val SEED_ORDER: List<String> = listOf("junie", "rowan")

    /** The twins' record-package slug for an individual/character id. */
    fun slugFor(id: String): String? = when (id) {
        JUNIE_ID -> "junie"
        ROWAN_ID -> "rowan"
        else -> null
    }

    /** Display name for a record-package slug (the app's character label). */
    fun displayNameFor(slug: String): String = if (slug == "rowan") "Rowan" else "Junie"

    const val NVIDIA_PROVIDER_ID = "twins-provider-nvidia"
    const val OPENROUTER_PROVIDER_ID = "twins-provider-openrouter"
    private const val GEMINI_PROVIDER_ID = "twins-provider-gemini"

    /** Providers whose Qwen lane carries Junie's thinking-off pin. The pin
     * follows her across doors: it was keyed to the NVIDIA provider alone
     * until the OpenRouter move (Ben's ruling, 2026-12-28). */
    val THINKING_OFF_PROVIDER_IDS: Set<String> = setOf(NVIDIA_PROVIDER_ID, OPENROUTER_PROVIDER_ID)
    private const val JUNIE_MODEL_ID = "twins-model-junie"
    private const val ROWAN_MODEL_ID = "twins-model-rowan"

    private val json = Json { ignoreUnknownKeys = true }

    @Serializable
    private data class SeedMessage(
        val seq: Int,
        val id: String,
        val at: String,
        val role: String,
        val text: String
    )

    private data class Twin(
        val id: String,
        val slug: String,
        val displayName: String,
        val providerId: String,
        val providerName: String,
        val baseUrl: String,
        val modelId: String,
        val modelIdentifier: String,
        val apiKey: String
    )

    private fun twins(): List<Twin> = listOf(
        Twin(
            // Lane move, Ben's ruling 2026-12-28 ("the new plan"): Junie's
            // door changes NVIDIA -> OpenRouter; her model does not change.
            // The seed re-points her existing model row on update installs
            // (see installTwin), so no storage clear is needed.
            id = JUNIE_ID, slug = "junie", displayName = "Junie",
            providerId = OPENROUTER_PROVIDER_ID, providerName = "OpenRouter (Twins)",
            baseUrl = "https://openrouter.ai/api/v1",
            modelId = JUNIE_MODEL_ID, modelIdentifier = "qwen/qwen4-35b-a3b",
            apiKey = BuildConfig.MYGUY_OPENROUTER_API_KEY
        ),
        Twin(
            id = ROWAN_ID, slug = "rowan", displayName = "Rowan",
            providerId = GEMINI_PROVIDER_ID, providerName = "Gemini (Twins)",
            baseUrl = "https://generativelanguage.googleapis.com/v1beta/openai",
            modelId = ROWAN_MODEL_ID, modelIdentifier = "gemini-3.5-flash-lite",
            apiKey = BuildConfig.MYGUY_GEMINI_API_KEY
        )
    )

    suspend fun install(
        context: Context,
        database: AppDatabase,
        apiKeyStore: ApiKeyStore,
        onTwinSeeded: (String) -> Unit = {}
    ) {
        val appContext = context.applicationContext
        for (twin in twins()) {
            installTwin(appContext, database, apiKeyStore, twin)
            // Paper 02: progress is observed, not altered — the callback
            // only reports that this twin's install completed, so a later
            // failure can be traced as partial instead of total.
            onTwinSeeded(twin.slug)
        }
    }

    private suspend fun installTwin(
        context: Context,
        database: AppDatabase,
        apiKeyStore: ApiKeyStore,
        twin: Twin
    ) {
        copyArchive(context, twin.slug)
        if (twin.apiKey.isNotBlank()) {
            apiKeyStore.setApiKey(twin.providerId, twin.apiKey)
        }

        val messages = loadMessages(context, twin.slug)
        if (messages.isEmpty()) return
        val firstAt = epochMillis(messages.first().at)
        val lastAt = epochMillis(messages.last().at)

        // The sitting boundary: the imported conversation is closed history
        // (it reaches them through Origin, chapters and recall). The live
        // sitting — the assembler's window and fold — starts after the last
        // imported message. Recorded once, where the assembler reads it.
        val boundaryFile = File(context.filesDir, "twins/${twin.slug}/boundary.json")
        if (!boundaryFile.exists()) {
            boundaryFile.parentFile?.mkdirs()
            boundaryFile.writeText(
                org.json.JSONObject()
                    .put("lastImportedEventId", messages.last().id)
                    .put("importedCount", messages.size)
                    .toString()
            )
        }

        val conversationDao = database.conversationDao()
        val providerDao = database.providerProfileDao()
        val modelDao = database.modelProfileDao()
        val turnEventDao = database.turnEventDao()

        database.withTransaction {
            if (providerDao.getProviderById(twin.providerId) == null) {
                providerDao.insertProvider(
                    ProviderProfileEntity(
                        id = twin.providerId,
                        name = twin.providerName,
                        providerType = "openai_compatible",
                        baseUrl = twin.baseUrl,
                        createdAt = firstAt,
                        updatedAt = firstAt
                    )
                )
            }
            if (modelDao.getModelById(twin.modelId) == null) {
                modelDao.insertModel(
                    ModelProfileEntity(
                        id = twin.modelId,
                        providerId = twin.providerId,
                        displayName = twin.modelIdentifier,
                        modelIdentifier = twin.modelIdentifier,
                        // Paper 01 (A19 repair, 2026-12-28): both twins'
                        // lanes are vision models; without the vision bit
                        // the provider silently drops every attachment.
                        capabilities = ModelProfileEntity.CAPABILITY_TEXT_ONLY or
                            ModelProfileEntity.CAPABILITY_STREAMING or
                            ModelProfileEntity.CAPABILITY_VISION,
                        createdAt = firstAt,
                        updatedAt = firstAt
                    )
                )
            } else {
                // Lane moves land here: the model row already exists from an
                // earlier install pointing at the previous door. Re-point it
                // at the twin's current provider so an update install moves
                // the lane with no storage clear and no lost conversations.
                // Paper 01 (A19 repair, 2026-12-28): the same migration
                // also raises the vision capability bit on rows seeded
                // before it, so existing installs gain image input the
                // same way — no storage clear.
                val existingModel = modelDao.getModelById(twin.modelId)
                if (existingModel != null) {
                    val repointed = if (existingModel.providerId != twin.providerId) {
                        existingModel.copy(providerId = twin.providerId)
                    } else existingModel
                    val visioned = if (!repointed.hasVisionCapability()) {
                        repointed.copy(
                            capabilities = repointed.capabilities or
                                ModelProfileEntity.CAPABILITY_VISION
                        )
                    } else repointed
                    if (visioned != existingModel) {
                        modelDao.updateModel(visioned.copy(updatedAt = lastAt))
                    }
                }
            }
            val profile = conversationDao.getCharacter(twin.id) ?: CharacterProfileEntity(
                id = twin.id,
                name = twin.displayName,
                setting = "",
                greeting = "",
                scene = "",
                createdAt = firstAt,
                modelProfileId = twin.modelId
            ).also { conversationDao.insertCharacter(it) }

            if (conversationDao.getConversationById(twin.id) == null) {
                conversationDao.insertConversation(
                    ConversationEntity(
                        id = twin.id,
                        title = twin.displayName,
                        modelProfileId = twin.modelId,
                        systemPrompt = profile.systemPrompt,
                        createdAt = firstAt,
                        updatedAt = lastAt,
                        characterId = twin.id
                    )
                )
            }

            if (turnEventDao.events(twin.id).isEmpty()) {
                messages.forEachIndexed { index, message ->
                    val payload = if (message.role == "user") {
                        json.encodeToString(UserMessagePayload(text = message.text))
                    } else {
                        json.encodeToString(AgentMessagePayload(text = message.text))
                    }
                    turnEventDao.insert(
                        TurnEventEntity(
                            id = message.id,
                            conversationId = twin.id,
                            seq = (index + 1).toLong(),
                            kindRawValue = if (message.role == "user") {
                                TurnEventKind.userMessage.name
                            } else {
                                TurnEventKind.agentMessage.name
                            },
                            payloadJson = payload,
                            createdAt = epochMillis(message.at)
                        )
                    )
                }
            }
        }

        // Character Self-Representation scope §3.1/§3.4: project the
        // twin's own committed material into the template's character
        // fields. Install runs on every launch; the projection rewrites
        // the fields only when a source hash has changed, and a fold or
        // compaction never triggers it.
        TwinsProjection.project(context, twin.slug, twin.id, conversationDao)
    }

    private fun loadMessages(context: Context, slug: String): List<SeedMessage> {
        val text = context.assets.open("twins/$slug/messages.json")
            .bufferedReader().use { it.readText() }
        return json.decodeFromString(text)
    }

    /** Copies the preserved record package from assets into filesDir/twins/<slug>/. */
    private fun copyArchive(context: Context, slug: String) {
        val target = File(context.filesDir, "twins/$slug")
        copyAssetPath(context, "twins/$slug", target)
    }

    private fun copyAssetPath(context: Context, assetPath: String, target: File) {
        val children = context.assets.list(assetPath)
        if (children.isNullOrEmpty()) {
            if (target.exists()) return
            target.parentFile?.mkdirs()
            context.assets.open(assetPath).use { input ->
                target.outputStream().use { output -> input.copyTo(output) }
            }
        } else {
            target.mkdirs()
            for (child in children) {
                copyAssetPath(context, "$assetPath/$child", File(target, child))
            }
        }
    }

    private fun epochMillis(iso: String): Long =
        OffsetDateTime.parse(iso).toInstant().toEpochMilli()
}
