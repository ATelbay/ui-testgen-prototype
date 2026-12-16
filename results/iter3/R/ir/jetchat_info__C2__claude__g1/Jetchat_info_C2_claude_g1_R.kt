package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

/** Generated from Test IR, scenario jetchat_info. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_info_C2_claude_g1_R {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the channel information.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Channel info")))
        device.waitForIdle()
        // [E1] The dialog says 'Functionality not available 🙈'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // Close the dialog.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("Close")))
        device.waitForIdle()
        // [E2] After closing, the dialog is no longer shown.
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // [E2] (invariant) The chat 'composers' is visible.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
    }
}
