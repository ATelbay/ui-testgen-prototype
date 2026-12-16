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
class Jetchat_info_C_codex_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the channel information in the 'composers' chat.
        one(device, By.clickable(true).hasDescendant(By.desc("Information"))).click()
        device.waitForIdle()
        // Verify that the dialog says 'Functionality not available 🙈'.
        assertText(device, By.text("Functionality not available 🙈").clazz("android.widget.TextView"), "Functionality not available 🙈")
        // Close the channel information dialog.
        one(device, By.clickable(true).hasDescendant(By.text("CLOSE"))).click()
        device.waitForIdle()
        // Verify that the 'composers' chat is visible after the dialog closes.
        assertVisible(device, By.text("composers").clazz("android.widget.TextView"))
    }
}
