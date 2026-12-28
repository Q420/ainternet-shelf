package com.xhyyxl.paperbutterfly

import android.app.Application
import com.xhyyxl.paperbutterfly.data.database.AppDatabase
import com.xhyyxl.paperbutterfly.data.repository.ConversationRepository
import com.xhyyxl.paperbutterfly.data.repository.ModelRepository
import com.xhyyxl.paperbutterfly.data.repository.ProviderRepository
import com.xhyyxl.paperbutterfly.data.repository.TurnEventRepository
import com.xhyyxl.paperbutterfly.domain.OpenAICompatibleProvider
import com.xhyyxl.paperbutterfly.domain.ImageUnderstandingPipeline
import com.xhyyxl.paperbutterfly.domain.ApiConfigManager
import com.xhyyxl.paperbutterfly.security.ApiKeyStore
import com.xhyyxl.paperbutterfly.localization.AppLocalization
import io.ktor.client.HttpClient
import io.ktor.client.engine.android.Android
import io.ktor.client.plugins.contentnegotiation.ContentNegotiation
import io.ktor.serialization.kotlinx.json.json
import kotlinx.coroutines.launch
import kotlinx.serialization.json.Json

class PaperButterflyApplication : Application() {
    val database: AppDatabase by lazy {
        AppDatabase.getInstance(this)
    }

    val providerRepository: ProviderRepository by lazy {
        ProviderRepository(database.providerProfileDao())
    }

    val modelRepository: ModelRepository by lazy {
        ModelRepository(database.modelProfileDao())
    }

    val conversationRepository: ConversationRepository by lazy {
        ConversationRepository(database)
    }

    val turnEventRepository: TurnEventRepository by lazy {
        TurnEventRepository(database.turnEventDao())
    }

    val apiKeyStore: ApiKeyStore by lazy {
        ApiKeyStore(this)
    }

    private val httpClient: HttpClient by lazy {
        HttpClient(Android) {
            install(ContentNegotiation) {
                json(Json {
                    ignoreUnknownKeys = true
                    coerceInputValues = true
                })
            }
        }
    }

    val modelProvider: OpenAICompatibleProvider by lazy {
        OpenAICompatibleProvider(client = httpClient)
    }

    val imageUnderstandingPipeline: ImageUnderstandingPipeline by lazy {
        ImageUnderstandingPipeline(
            client = httpClient,
            messageRepository = turnEventRepository,
            apiKeyStore = apiKeyStore
        )
    }

    val apiConfigManager: ApiConfigManager by lazy {
        ApiConfigManager(
            providerRepository = providerRepository,
            apiKeyStore = apiKeyStore
        )
    }

    override fun onCreate() {
        super.onCreate()
        AppLocalization.initialize(this)
        com.xhyyxl.paperbutterfly.openui.OpenUIRuntime.initialize(this)
        // Twins first-launch migration (adoption scope §3). Idempotent; the
        // installer checks what already exists before writing anything.
        // Paper 02 (2026-12-28): the install leaves a trace. RUNNING is
        // persisted synchronously before the asynchronous install begins,
        // so the startup gate can never present empty homes ahead of a
        // failure; the outcome — success, or the original throwable — is
        // recorded when the install settles. Seeding itself is unchanged.
        com.xhyyxl.paperbutterfly.twins.SeedStatus.recordRunning(this)
        kotlinx.coroutines.CoroutineScope(
            kotlinx.coroutines.SupervisorJob() + kotlinx.coroutines.Dispatchers.IO
        ).launch {
            val completed = mutableListOf<String>()
            runCatching {
                com.xhyyxl.paperbutterfly.twins.TwinsSeed.install(
                    this@PaperButterflyApplication, database, apiKeyStore,
                    onTwinSeeded = { completed += it }
                )
            }.onSuccess {
                com.xhyyxl.paperbutterfly.twins.SeedStatus.recordSuccess(
                    this@PaperButterflyApplication, completed
                )
            }.onFailure { error ->
                android.util.Log.e("TwinsSeed", "Twins seeding failed", error)
                com.xhyyxl.paperbutterfly.twins.SeedStatus.recordFailed(
                    this@PaperButterflyApplication,
                    completed,
                    com.xhyyxl.paperbutterfly.twins.TwinsSeed.SEED_ORDER
                        .firstOrNull { it !in completed },
                    error
                )
            }
        }
    }
}
