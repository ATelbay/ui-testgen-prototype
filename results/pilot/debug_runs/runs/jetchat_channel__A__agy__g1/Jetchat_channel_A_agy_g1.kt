package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.Until
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Jetchat_channel_A_agy_g1 {

    @Test
    fun switchChannelToDroidconNyc() {
        val device = AppLauncher.launch("com.example.compose.jetchat")

        // Open the navigation drawer
        UiChecks.one(device, By.desc("Open navigation drawer")).click()
        assertTrue(
            "Navigation drawer did not open",
            device.wait(Until.hasObject(By.desc("Close navigation menu")), UiChecks.TIMEOUT_MS)
        )

        // Select the 'droidcon-nyc' channel
        UiChecks.one(device, By.text("droidcon-nyc")).click()
        assertTrue(
            "Navigation drawer did not close after selecting channel",
            device.wait(Until.gone(By.desc("Close navigation menu")), UiChecks.TIMEOUT_MS)
        )

        // Verify the chat header shows 'droidcon-nyc'
        val headerWithChannel = By.hasChild(By.desc("Open navigation drawer"))
            .hasChild(By.text("droidcon-nyc"))
        UiChecks.assertVisible(device, headerWithChannel)
        UiChecks.assertVisible(device, By.text("droidcon-nyc"))
    }
}
