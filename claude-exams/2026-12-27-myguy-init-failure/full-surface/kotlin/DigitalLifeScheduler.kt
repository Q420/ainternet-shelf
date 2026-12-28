package com.xhyyxl.paperbutterfly.digitallife

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.content.Context
import android.content.pm.ServiceInfo
import android.os.Build
import androidx.core.app.NotificationCompat
import androidx.work.CoroutineWorker
import androidx.work.ExistingWorkPolicy
import androidx.work.ForegroundInfo
import androidx.work.OneTimeWorkRequestBuilder
import androidx.work.WorkManager
import androidx.work.WorkerParameters
import androidx.work.WorkInfo
import com.xhyyxl.paperbutterfly.PaperButterflyApplication
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.json.JSONObject
import java.io.File
import java.util.concurrent.TimeUnit

class DigitalLifeWorker(context: Context, parameters: WorkerParameters) :
    CoroutineWorker(context, parameters) {
    override suspend fun doWork(): Result {
        return try {
            (applicationContext as PaperButterflyApplication).digitalLifeReady.await()
            setForeground(DigitalLifeScheduler.foregroundInfo(applicationContext))
            val result = DigitalLifeRuntime.runAction(applicationContext, "pass")
            if (result.optString("output").contains("already running")) {
                DigitalLifeScheduler.scheduleRetry(applicationContext, 60_000L)
            } else {
                DigitalLifeScheduler.scheduleNextAfterPass(applicationContext)
            }
            Result.success()
        } catch (cancelled: CancellationException) {
            throw cancelled
        } catch (_: Exception) {
            Result.retry()
        }
    }
}

object DigitalLifeScheduler {
    private const val WORK_NAME = "my-guy-life-clock"
    private const val CHANNEL = "my-guy-life"

    fun scheduleNext(context: Context) {
        schedule(context, appendAfterCurrent = false)
    }

    fun scheduleNextAfterPass(context: Context) {
        schedule(context, appendAfterCurrent = true)
    }

    private fun schedule(context: Context, appendAfterCurrent: Boolean) {
        val workManager = WorkManager.getInstance(context)
        if (!appendAfterCurrent) {
            val current = workManager.getWorkInfosForUniqueWork(WORK_NAME).get()
            if (current.any { it.state == WorkInfo.State.RUNNING }) return
        }
        val alarm = runCatching {
            val file = File(context.filesDir, "digital-life/next_alarm.json")
            if (file.isFile) JSONObject(file.readText()) else JSONObject()
        }.getOrDefault(JSONObject())
        val at = alarm.optLong("epoch_ms", 0L)
        if (at <= 0L) {
            if (!appendAfterCurrent) workManager.cancelUniqueWork(WORK_NAME)
            return
        }
        val delay = (at - System.currentTimeMillis()).coerceAtLeast(1_000L)
        val request = OneTimeWorkRequestBuilder<DigitalLifeWorker>()
            .setInitialDelay(delay, TimeUnit.MILLISECONDS)
            .build()
        workManager.enqueueUniqueWork(
            WORK_NAME,
            if (appendAfterCurrent) ExistingWorkPolicy.APPEND_OR_REPLACE else ExistingWorkPolicy.REPLACE,
            request
        )
    }

    fun scheduleRetry(context: Context, delayMs: Long) {
        val request = OneTimeWorkRequestBuilder<DigitalLifeWorker>()
            .setInitialDelay(delayMs.coerceAtLeast(1_000L), TimeUnit.MILLISECONDS)
            .build()
        WorkManager.getInstance(context).enqueueUniqueWork(
            WORK_NAME, ExistingWorkPolicy.REPLACE, request
        )
    }

    fun foregroundInfo(context: Context): ForegroundInfo {
        val manager = context.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        if (Build.VERSION.SDK_INT >= 26) {
            manager.createNotificationChannel(
                NotificationChannel(CHANNEL, "Digital Life", NotificationManager.IMPORTANCE_LOW)
            )
        }
        val notification: Notification = NotificationCompat.Builder(context, CHANNEL)
            .setSmallIcon(android.R.drawable.ic_lock_idle_alarm)
            .setContentTitle("Digital Life")
            .setContentText("Keeping the two life cycles on schedule")
            .setOngoing(true)
            .setOnlyAlertOnce(true)
            .build()
        return if (Build.VERSION.SDK_INT >= 29) {
            ForegroundInfo(7026, notification, ServiceInfo.FOREGROUND_SERVICE_TYPE_DATA_SYNC)
        } else {
            ForegroundInfo(7026, notification)
        }
    }
}
