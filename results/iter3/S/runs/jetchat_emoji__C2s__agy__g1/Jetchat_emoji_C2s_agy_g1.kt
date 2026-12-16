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

/** Generated from Test IR, scenario jetchat_emoji. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_emoji_C2s_agy_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the emoji selector
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Show Emoji selector")))
        device.waitForIdle()
        // [E1] Verify the emoji selector is shown
        assertVisible(device, By.pkg("com.example.compose.jetchat").desc("Emoji selector"))
        // Choose the emoji 😀
        click(device, By.pkg("com.example.compose.jetchat").text("😀").clickable(true))
        device.waitForIdle()
        // Send the message
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] Verify the conversation shows the new message '😀'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("😀").clazz("android.widget.TextView").clickable(false))
    }
}
