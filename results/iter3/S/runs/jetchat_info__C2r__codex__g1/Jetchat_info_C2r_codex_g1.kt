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
class Jetchat_info_C2r_codex_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Tap the Information button in the composers chat.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Information")))
        device.waitForIdle()
        // [E1] Verify that the dialog says 'Functionality not available 🙈'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // Tap CLOSE to dismiss the channel information dialog.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("CLOSE")))
        device.waitForIdle()
        // [E2] Verify that the channel information dialog is no longer shown.
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // [E2] Verify that the composers chat is visible after closing the dialog.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").clazz("android.widget.TextView"))
    }
}
