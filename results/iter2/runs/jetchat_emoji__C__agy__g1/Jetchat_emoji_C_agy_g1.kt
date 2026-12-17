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
class Jetchat_emoji_C_agy_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the emoji selector in the 'composers' chat
        one(device, By.clickable(true).hasDescendant(By.desc("Show Emoji selector"))).click()
        device.waitForIdle()
        // Verify the emoji selector is shown after opening it
        assertVisible(device, By.desc("Emoji selector"))
        // Choose the emoji 😀
        one(device, By.text("😀").clickable(true)).click()
        device.waitForIdle()
        // Send the emoji message
        one(device, By.clickable(true).hasDescendant(By.desc("Send"))).click()
        device.waitForIdle()
        // Verify the conversation shows the new message '😀'
        assertVisible(device, By.text("😀"))
    }
}
