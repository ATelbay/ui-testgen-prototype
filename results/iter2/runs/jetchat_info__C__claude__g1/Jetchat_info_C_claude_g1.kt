package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

/** Generated from Test IR, scenario jetchat_info. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_info_C_claude_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // In the 'composers' chat, open the channel information
        one(device, By.clickable(true).hasDescendant(By.desc("Information"))).click()
        device.waitForIdle()
        // The dialog says 'Functionality not available 🙈'.
        assertVisible(device, By.text("Functionality not available 🙈"))
        // close the dialog that appears
        one(device, By.clickable(true).hasDescendant(By.text("CLOSE"))).click()
        device.waitForIdle()
        // After closing, the dialog is no longer shown and the chat 'composers' is visible.
        assertVisible(device, By.text("composers"))
    }
}
