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
class Jetchat_info_C2_agy_g1_R {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open channel information
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Channel info")))
        device.waitForIdle()
        // [E1] Verify the dialog says 'Functionality not available 🙈'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // Close the dialog
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("Close")))
        device.waitForIdle()
        // [E2] Verify the dialog is no longer shown
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // [E2] Verify the chat 'composers' is visible
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
    }
}
