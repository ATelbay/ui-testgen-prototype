package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.UiObject2
import androidx.test.uiautomator.Until
import org.junit.Assert.assertNotNull
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher

@RunWith(AndroidJUnit4::class)
class Jetchat_profile_A_claude_g1 {

    private val pkg = "com.example.compose.jetchat"
    private val timeout = 10_000L

    private fun UiDevice.need(selector: androidx.test.uiautomator.BySelector, what: String): UiObject2 {
        val obj = wait(Until.findObject(selector), timeout)
        assertNotNull("Not found: $what", obj)
        return obj
    }

    @Test
    fun openTaylorBrooksProfileFromDrawer() {
        val device = AppLauncher.launch(pkg)

        // Open navigation drawer
        device.need(By.desc("Open navigation drawer"), "navigation drawer button").click()
        device.need(By.text("Recent Profiles"), "'Recent Profiles' section")

        // Open Taylor Brooks' profile from the drawer
        device.need(By.text("Taylor Brooks"), "Taylor Brooks in drawer").click()

        // Verify profile content
        device.need(By.text("Display name"), "Display name label")
        device.need(By.text("taylor"), "display name 'taylor'")
        device.need(By.text("Away"), "status 'Away'")
        device.need(By.text("Senior Android Dev at Openlane"), "position")
    }
}
