package com.xhyyxl.paperbutterfly.twins

import android.content.Context
import android.util.Log

/**
 * SeedStatus — Paper 02 (2026-12-28): the twins' seeding leaves a trace.
 *
 * Before this, TwinsSeed.install ran inside a bare runCatching whose result
 * was discarded: a failed seed (the corrupted-key-store first install of
 * 2026-12-27) left no log, no marker, and the app opened on empty homes as
 * though nothing had happened. This store is the trace: one small
 * app-private persisted startup state, three states, written synchronously
 * (commit) so RUNNING is on disk before the asynchronous install begins —
 * the Activity can never race ahead and present empty homes first.
 *
 * RUNNING — seeding has started but has not completed.
 * SUCCESS — seeding completed; the record names the twins that completed.
 * FAILED  — seeding threw; the record preserves the original exception
 *           (class, message, stack trace) and the twins that completed
 *           before the failure, so a partial installation is reported as
 *           incomplete — never as "nothing was seeded", never as success.
 *
 * A later launch replaces the state: RUNNING at start, then SUCCESS or
 * FAILED, so a resolved failure does not linger after it is fixed.
 *
 * This is an application startup record, not an event in either twin's
 * personal history, so it lives in app-private preferences, not in a
 * twin's record package, and it does not depend on either twin having
 * been successfully seeded. Recording only: nothing about what seeding
 * does changes — no retry, no repair, no install-order change.
 */
object SeedStatus {
    enum class State { RUNNING, SUCCESS, FAILED }

    data class Snapshot(
        val state: State,
        val completed: List<String>,
        val failedTwin: String?,
        val errorClass: String?,
        val errorMessage: String?,
        val errorTrace: String?,
        val atMillis: Long
    )

    private const val PREFS = "twins_seed_status"
    private const val TAG = "SeedStatus"
    private const val KEY_STATE = "state"
    private const val KEY_COMPLETED = "completed"
    private const val KEY_FAILED_TWIN = "failed_twin"
    private const val KEY_ERROR_CLASS = "error_class"
    private const val KEY_ERROR_MESSAGE = "error_message"
    private const val KEY_ERROR_TRACE = "error_trace"
    private const val KEY_AT = "at"
    private const val MAX_TRACE_CHARS = 8000

    private fun prefs(context: Context) =
        context.applicationContext.getSharedPreferences(PREFS, Context.MODE_PRIVATE)

    fun recordRunning(context: Context) {
        val written = prefs(context).edit()
            .putString(KEY_STATE, State.RUNNING.name)
            .remove(KEY_COMPLETED)
            .remove(KEY_FAILED_TWIN)
            .remove(KEY_ERROR_CLASS)
            .remove(KEY_ERROR_MESSAGE)
            .remove(KEY_ERROR_TRACE)
            .putLong(KEY_AT, System.currentTimeMillis())
            .commit()
        if (!written) Log.w(TAG, "SeedStatus: RUNNING state commit failed")
    }

    fun recordSuccess(context: Context, completed: List<String>) {
        val written = prefs(context).edit()
            .putString(KEY_STATE, State.SUCCESS.name)
            .putString(KEY_COMPLETED, completed.joinToString(","))
            .remove(KEY_FAILED_TWIN)
            .remove(KEY_ERROR_CLASS)
            .remove(KEY_ERROR_MESSAGE)
            .remove(KEY_ERROR_TRACE)
            .putLong(KEY_AT, System.currentTimeMillis())
            .commit()
        if (!written) Log.w(TAG, "SeedStatus: SUCCESS state commit failed")
    }

    fun recordFailed(
        context: Context,
        completed: List<String>,
        failedTwin: String?,
        error: Throwable
    ) {
        val trace = error.stackTraceToString().take(MAX_TRACE_CHARS)
        val written = prefs(context).edit()
            .putString(KEY_STATE, State.FAILED.name)
            .putString(KEY_COMPLETED, completed.joinToString(","))
            .putString(KEY_FAILED_TWIN, failedTwin)
            .putString(KEY_ERROR_CLASS, error.javaClass.name)
            .putString(KEY_ERROR_MESSAGE, error.message)
            .putString(KEY_ERROR_TRACE, trace)
            .putLong(KEY_AT, System.currentTimeMillis())
            .commit()
        if (!written) Log.w(TAG, "SeedStatus: FAILED state commit failed", error)
    }

    /** The current snapshot, or null if nothing has ever been recorded. */
    fun read(context: Context): Snapshot? {
        val p = prefs(context)
        val stateName = p.getString(KEY_STATE, null) ?: return null
        val state = runCatching { State.valueOf(stateName) }.getOrNull() ?: return null
        val completed = p.getString(KEY_COMPLETED, null)
            ?.split(",")?.filter { it.isNotBlank() } ?: emptyList()
        return Snapshot(
            state = state,
            completed = completed,
            failedTwin = p.getString(KEY_FAILED_TWIN, null),
            errorClass = p.getString(KEY_ERROR_CLASS, null),
            errorMessage = p.getString(KEY_ERROR_MESSAGE, null),
            errorTrace = p.getString(KEY_ERROR_TRACE, null),
            atMillis = p.getLong(KEY_AT, 0L)
        )
    }
}
