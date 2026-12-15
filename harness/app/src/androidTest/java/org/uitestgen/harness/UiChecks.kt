package org.uitestgen.harness

import androidx.test.uiautomator.BySelector
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.UiObject2
import androidx.test.uiautomator.Until
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue

/**
 * Lookups used by the code emitter (Table 1 of the IHCAIS 2026 paper):
 * every lookup requires exactly one match, and visibility checks require
 * non-empty visible bounds. Both fail on timeout.
 */
object UiChecks {
    const val TIMEOUT_MS = 5_000L

    fun one(device: UiDevice, selector: BySelector, timeoutMs: Long = TIMEOUT_MS): UiObject2 {
        val found: List<UiObject2> = device.wait(Until.findObjects(selector), timeoutMs) ?: emptyList()
        assertEquals("expected exactly one match for $selector", 1, found.size)
        return found[0]
    }

    fun assertVisible(device: UiDevice, selector: BySelector, timeoutMs: Long = TIMEOUT_MS) {
        val bounds = one(device, selector, timeoutMs).visibleBounds
        assertTrue("$selector has empty visible bounds: $bounds", bounds.width() > 0 && bounds.height() > 0)
    }

    fun assertText(device: UiDevice, selector: BySelector, expected: String, timeoutMs: Long = TIMEOUT_MS) {
        assertEquals("text of $selector", expected, one(device, selector, timeoutMs).text)
    }
}
