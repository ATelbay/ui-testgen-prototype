package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Jetchat_emoji_A_codex_g1 {
    @Test
    fun sendGrinningFaceInComposersChat() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        val emoji = "😀"
        val picker = By.desc("Emoji selector")
        val emojiTile = By.text(emoji).clickable(true).hasAncestor(By.desc("Emoji selector"))
        val emojiMessage = By.clazz("android.widget.TextView").text(emoji).clickable(false)

        UiChecks.assertVisible(device, By.text("composers"))
        UiChecks.assertAbsent(device, emojiMessage)

        UiChecks.click(device, By.desc("Show Emoji selector"))
        UiChecks.assertVisible(device, picker)
        UiChecks.click(device, emojiTile)
        UiChecks.assertVisible(device, By.clazz("android.widget.EditText").text(emoji))

        UiChecks.click(device, By.desc("Send"))
        UiChecks.assertVisible(device, emojiMessage)
    }
}
