package com.xhyyxl.paperbutterfly.digitallife

import android.content.Context
import com.xhyyxl.paperbutterfly.PaperButterflyApplication
import com.xhyyxl.paperbutterfly.data.entity.MessageEntity
import com.xhyyxl.paperbutterfly.domain.ChatRequest
import com.xhyyxl.paperbutterfly.domain.ChatResponder
import com.xhyyxl.paperbutterfly.domain.MessageEntityStub
import com.xhyyxl.paperbutterfly.domain.ModelStep
import com.xhyyxl.paperbutterfly.domain.ReasoningPreference
import kotlinx.coroutines.delay

/** Native streaming chat; the Digital Life record and assembled context remain authoritative. */
class MyGuyChatResponder(
    private val context: Context,
    private val slot: String,
    private val app: PaperButterflyApplication
) : ChatResponder {
    override suspend fun respond(request: ChatRequest): String {
        val user = request.history.lastOrNull { it.role == MessageEntity.ROLE_USER }
            ?: throw IllegalArgumentException("The creator's message is missing.")
        val prepared = DigitalLifeRuntime.prepareTurn(
            context, slot, user.text, user.imageAttachmentsJson.orEmpty()
        )
        try {
            val system = prepared.getString("system")
            val shownText = prepared.optString("user_text", user.text)
            val effectiveHistory = listOf(
                MessageEntityStub(role = MessageEntity.ROLE_SYSTEM, text = system),
                user.copy(text = shownText)
            )
            val nativeRequest = request.copy(
                history = effectiveHistory,
                webSearchEnabled = false,
                coordinateNativeSearch = false,
                turnContext = null,
                webResearch = null,
                creationTools = null,
                allowsGenerativeUI = false,
                disableThinking = true,
                reasoningPreference = ReasoningPreference.LOWEST_SUPPORTED,
                appGuide = null,
                characterCreator = null
            )
            val step = ModelStep(request = nativeRequest, streaming = true)
            DigitalLifeRuntime.waitForPace(context, slot)
            var result: com.xhyyxl.paperbutterfly.domain.ModelReply? = null
            for (attempt in 0..3) {
                try {
                    result = app.modelProvider.sample(step)
                    break
                } catch (failure: Exception) {
                    val is503 = failure.message?.contains("503") == true
                    if (!is503 || attempt == 3) throw failure
                    DigitalLifeRuntime.setPause(context, slot, attempt + 1)
                    delay(10_000)
                }
            }
            DigitalLifeRuntime.clearPause(context, slot)
            val reply = result?.text?.trim().orEmpty()
            check(reply.isNotEmpty()) { "The pinned model returned no reply." }
            DigitalLifeRuntime.commitTurn(
                context, slot, reply,
                result?.inputTokens ?: 0, result?.outputTokens ?: 0
            )
            return reply
        } catch (failure: Exception) {
            runCatching {
                DigitalLifeRuntime.recordFailure(
                    context, slot, failure.message ?: failure.javaClass.simpleName
                )
            }
            runCatching { DigitalLifeRuntime.clearPause(context, slot) }
            runCatching { DigitalLifeRuntime.abortTurn(context, slot) }
            throw failure
        } finally {
            runCatching { DigitalLifeRuntime.markPaceEnd(context, slot) }
        }
    }
}
