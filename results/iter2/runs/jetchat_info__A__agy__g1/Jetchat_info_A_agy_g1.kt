package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Jetchat_info_A_agy_g1 {
    @Test
    fun openAndCloseChannelInfoDialog() {
        val device = AppLauncher.launch("com.example.compose.jetchat")

        UiChecks.assertVisible(device, By.text("composers"))

        UiChecks.click(device, By.desc("Information"))

        val dialogTextSelector = By.text("Functionality not available \uD83D\uDE48")
        UiChecks.assertVisible(device, dialogTextSelector)

        UiChecks.click(device, By.text("CLOSE"))

        UiChecks.assertAbsent(device, dialogTextSelector)
        UiChecks.assertVisible(device, By.text("composers"))
    }
}
