package org.uitestgen.harness

import android.os.SystemClock
import androidx.test.uiautomator.By
import androidx.test.uiautomator.BySelector
import androidx.test.uiautomator.StaleObjectException
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.UiObject2
import androidx.test.uiautomator.Until
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue

/**
 * Lookups used by the code emitter (Table 1 of the IHCAIS 2026 paper):
 * every lookup requires exactly one match, and visibility checks require
 * non-empty visible bounds. Both fail on timeout.
 *
 * IR v2 adds stale-safe actions: Jetpack Compose may recompose a node between the
 * lookup and the action (StaleObjectException); the lookup is then repeated, at most
 * STALE_RETRIES times. Actions are never repeated after they have taken effect.
 */
object UiChecks {
    const val TIMEOUT_MS = 5_000L
    const val STALE_RETRIES = 3
    const val POLL_MS = 100L

    fun one(device: UiDevice, selector: BySelector, timeoutMs: Long = TIMEOUT_MS): UiObject2 {
        val found: List<UiObject2> = device.wait(Until.findObjects(selector), timeoutMs) ?: emptyList()
        assertEquals("expected exactly one match for $selector", 1, found.size)
        return found[0]
    }

    /**
     * IR v2: exactly one match, waiting for it to settle. A transient second match (e.g. the
     * collapsed and the expanded Compose search field during a transition) is tolerated until
     * the timeout; a persistent ambiguity or absence still fails.
     */
    fun oneStable(device: UiDevice, selector: BySelector, timeoutMs: Long = TIMEOUT_MS): UiObject2 {
        val deadline = SystemClock.uptimeMillis() + timeoutMs
        var found: List<UiObject2> = device.findObjects(selector)
        while (found.size != 1 && SystemClock.uptimeMillis() < deadline) {
            device.waitForIdle(POLL_MS)
            found = device.findObjects(selector)
        }
        assertEquals("expected exactly one match for $selector", 1, found.size)
        return found[0]
    }

    private fun <T> staleSafe(device: UiDevice, block: () -> T): T {
        var last: StaleObjectException? = null
        repeat(STALE_RETRIES) {
            try {
                return block()
            } catch (e: StaleObjectException) {
                last = e
                device.waitForIdle()
            }
        }
        throw last!!
    }

    fun assertVisible(device: UiDevice, selector: BySelector, timeoutMs: Long = TIMEOUT_MS) {
        val bounds = staleSafe(device) { oneStable(device, selector, timeoutMs).visibleBounds }
        assertTrue("$selector has empty visible bounds: $bounds", bounds.width() > 0 && bounds.height() > 0)
    }

    fun assertText(device: UiDevice, selector: BySelector, expected: String, timeoutMs: Long = TIMEOUT_MS) {
        assertEquals("text of $selector", expected, staleSafe(device) { oneStable(device, selector, timeoutMs).text })
    }

    /** IR v2: the target must not be shown (waits until it is gone). */
    fun assertAbsent(device: UiDevice, selector: BySelector, timeoutMs: Long = TIMEOUT_MS) {
        assertTrue("$selector is still shown", device.wait(Until.gone(selector), timeoutMs))
    }

    /** IR v2: tap with a fresh lookup if the node went stale before the click. */
    fun click(device: UiDevice, selector: BySelector, timeoutMs: Long = TIMEOUT_MS) {
        staleSafe(device) { oneStable(device, selector, timeoutMs).click() }
    }

    /** IR v2: replace the text with a fresh lookup on stale nodes, then check that the text arrived. */
    fun replaceText(device: UiDevice, selector: BySelector, text: String, timeoutMs: Long = TIMEOUT_MS) {
        staleSafe(device) { oneStable(device, selector, timeoutMs).text = text }
        if (text.isNotEmpty()) {
            assertTrue("text '$text' was not entered", device.wait(Until.hasObject(By.text(text)), timeoutMs))
        }
    }
}
