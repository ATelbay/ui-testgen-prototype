package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Jetchat_emoji_A_agy_g1 {

    @Test
    fun sendEmojiInComposersChat() {
        val device = AppLauncher.launch(PACKAGE_NAME)

        // Confirm we are in the 'composers' chat and no grinning face message is shown yet.
        UiChecks.assertVisible(device, By.text("composers"))
        UiChecks.assertAbsent(device, By.text(GRINNING_FACE))

        // Open the emoji selector.
        UiChecks.click(
            device,
            By.clickable(true).hasDescendant(By.desc("Show Emoji selector")),
        )

        // Expected result 1: after opening it, the emoji selector is shown.
        UiChecks.assertVisible(device, By.desc("Emoji selector"))

        // Choose the 😀 emoji from the emoji selector.
        UiChecks.click(
            device,
            By.clazz("android.widget.TextView").text(GRINNING_FACE).clickable(true),
        )

        // Send the message once the Send button is enabled.
        UiChecks.click(
            device,
            By.clickable(true).enabled(true).hasDescendant(By.desc("Send")),
        )

        // Expected result 2: after sending, the conversation shows a new message '😀'.
        UiChecks.assertAbsent(device, By.desc("Emoji selector"))
        UiChecks.assertVisible(
            device,
            By.clazz("android.widget.TextView").text(GRINNING_FACE).clickable(false),
        )
        UiChecks.assertVisible(
            device,
            By.scrollable(true).hasDescendant(By.text(GRINNING_FACE)),
        )
    }

    companion object {
        private const val PACKAGE_NAME = "com.example.compose.jetchat"
        private const val GRINNING_FACE = "\uD83D\uDE00" // 😀
    }
}
