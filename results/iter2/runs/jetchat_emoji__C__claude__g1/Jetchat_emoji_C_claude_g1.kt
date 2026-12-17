package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

/** Generated from Test IR, scenario jetchat_emoji. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_emoji_C_claude_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // open the emoji selector
        one(device, By.clickable(true).hasDescendant(By.desc("Show Emoji selector"))).click()
        device.waitForIdle()
        // After opening it, the emoji selector is shown.
        assertVisible(device, By.desc("Emoji selector"))
        // choose the emoji 😀
        one(device, By.text("😀")).click()
        device.waitForIdle()
        // send it as a message
        one(device, By.clickable(true).hasDescendant(By.desc("Send"))).click()
        device.waitForIdle()
        // After sending, the conversation shows a new message '😀'.
        assertVisible(device, By.text("😀").clazz("android.widget.TextView"))
    }
}
