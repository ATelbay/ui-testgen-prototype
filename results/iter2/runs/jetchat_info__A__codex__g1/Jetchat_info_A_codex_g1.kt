package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Jetchat_info_A_codex_g1 {
    @Test
    fun opensAndClosesComposersChannelInformation() {
        val packageName = "com.example.compose.jetchat"
        val device = AppLauncher.launch(packageName)
        val channelTitle = By.text("composers").pkg(packageName)
        val information = By.desc("Information").pkg(packageName)
        val dialogMessage = By.text("Functionality not available 🙈").pkg(packageName)
        val close = By.text("CLOSE").pkg(packageName)

        UiChecks.assertVisible(device, channelTitle)
        UiChecks.click(device, information)
        UiChecks.assertVisible(device, dialogMessage)

        UiChecks.click(device, close)
        UiChecks.assertAbsent(device, dialogMessage)
        UiChecks.assertAbsent(device, close)
        UiChecks.assertVisible(device, channelTitle)
    }
}
