package com.xhyyxl.paperbutterfly

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.viewModels
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.produceState
import androidx.compose.runtime.withFrameNanos
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.colorResource
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.core.splashscreen.SplashScreen.Companion.installSplashScreen
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.repeatOnLifecycle
import androidx.navigation.compose.rememberNavController
import com.xhyyxl.paperbutterfly.localization.AppLocalization
import com.xhyyxl.paperbutterfly.localization.AppLanguage
import com.xhyyxl.paperbutterfly.ui.navigation.AppNavHost
import com.xhyyxl.paperbutterfly.ui.theme.PaperButterflyTheme
import com.xhyyxl.paperbutterfly.updates.UpdateDialog
import com.xhyyxl.paperbutterfly.updates.UpdateViewModel
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

/** Paper 02 gate state: Loading until the first persisted status read lands. */
private sealed interface SeedGate {
    data object Loading : SeedGate
    data class Known(
        val snapshot: com.xhyyxl.paperbutterfly.twins.SeedStatus.Snapshot?
    ) : SeedGate
}

class MainActivity : ComponentActivity() {
    private val updates by viewModels<UpdateViewModel>()

    override fun onCreate(savedInstanceState: Bundle?) {
        installSplashScreen()
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            val language by AppLocalization.selection.collectAsState()
            val storeReady by produceState(false) {
                withContext(Dispatchers.IO) {
                    (application as PaperButterflyApplication).database.openHelper.readableDatabase
                }
                value = true
            }
            // Paper 02 startup gate: while the twins' seeding is RUNNING the
            // launch screen stays up; on FAILED the app says so instead of
            // opening on empty homes. SUCCESS (or nothing recorded) proceeds.
            // Loading is distinct from "no status recorded": the launch
            // screen holds until the FIRST persisted read has landed, so
            // the navigation host can never appear ahead of the RUNNING
            // record the Application wrote synchronously in onCreate.
            val seedGate by produceState<SeedGate>(SeedGate.Loading) {
                while (true) {
                    val snapshot = withContext(Dispatchers.IO) {
                        com.xhyyxl.paperbutterfly.twins.SeedStatus.read(applicationContext)
                    }
                    value = SeedGate.Known(snapshot)
                    if (snapshot == null ||
                        snapshot.state != com.xhyyxl.paperbutterfly.twins.SeedStatus.State.RUNNING
                    ) break
                    kotlinx.coroutines.delay(300)
                }
            }
            val seedRead = seedGate is SeedGate.Known
            val seed = (seedGate as? SeedGate.Known)?.snapshot
            val navigation = rememberNavController()
            PaperButterflyTheme {
                if (!storeReady || !seedRead ||
                    seed?.state == com.xhyyxl.paperbutterfly.twins.SeedStatus.State.RUNNING
                ) {
                    Box(Modifier.fillMaxSize().background(colorResource(R.color.launch_background)),
                        contentAlignment = Alignment.Center) {
                        Image(painterResource(R.drawable.launch_brand), contentDescription = null,
                            modifier = Modifier.size(288.dp))
                        Text(if (language == AppLanguage.ENGLISH) "PaperButterfly" else "纸蝴蝶",
                            modifier = Modifier.offset(y = 44.dp),
                            style = MaterialTheme.typography.headlineSmall.copy(fontWeight = FontWeight.SemiBold),
                            color = colorResource(R.color.launch_wordmark))
                    }
                    return@PaperButterflyTheme
                }
                if (seedRead &&
                    seed?.state == com.xhyyxl.paperbutterfly.twins.SeedStatus.State.FAILED
                ) {
                    val failure = seed
                    Box(Modifier.fillMaxSize().background(colorResource(R.color.launch_background)),
                        contentAlignment = Alignment.Center) {
                        androidx.compose.foundation.layout.Column(
                            horizontalAlignment = Alignment.CenterHorizontally,
                            modifier = Modifier.padding(32.dp)
                        ) {
                            Text(
                                if (language == AppLanguage.ENGLISH) {
                                    "Junie and Rowan could not be set up."
                                } else {
                                    "Junie 和 Rowan 未能完成设置。"
                                },
                                style = MaterialTheme.typography.headlineSmall.copy(fontWeight = FontWeight.SemiBold),
                                color = colorResource(R.color.launch_wordmark)
                            )
                            val detail = listOfNotNull(
                                failure?.failedTwin?.let { slug ->
                                    if (language == AppLanguage.ENGLISH) {
                                        "Seeding did not complete: ${
                                            com.xhyyxl.paperbutterfly.twins.TwinsSeed.displayNameFor(slug)
                                        }"
                                    } else {
                                        "设置未完成：${
                                            com.xhyyxl.paperbutterfly.twins.TwinsSeed.displayNameFor(slug)
                                        }"
                                    }
                                },
                                failure?.errorClass,
                                failure?.errorMessage
                            ).joinToString("\n")
                            if (detail.isNotBlank()) {
                                Text(
                                    detail,
                                    modifier = Modifier.padding(top = 16.dp),
                                    style = MaterialTheme.typography.bodyMedium,
                                    color = colorResource(R.color.launch_wordmark)
                                )
                            }
                        }
                    }
                    return@PaperButterflyTheme
                }
                val update by updates.state.collectAsState()
                key(language) {
                    AppNavHost(updates, navigation)
                    update.prompt?.let { prompt ->
                        UpdateDialog(prompt, updates::defer, updates::download, updates::cancelDownload) {
                            updates.install(this)
                        }
                    }
                }
                LaunchedEffect(updates) {
                    withFrameNanos { }
                    lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) { updates.check() }
                }
            }
        }
    }
}
