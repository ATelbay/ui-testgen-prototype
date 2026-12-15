package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

/** Generated from Test IR, scenario jetchat_profile. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_profile_B_codex_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the navigation drawer.
        one(device, By.clickable(true).hasDescendant(By.desc("Open navigation drawer"))).click()
        device.waitForIdle()
        // Open Taylor Brooks's profile from the Recent Profiles section.
        one(device, By.clickable(true).hasDescendant(By.text("Taylor Brooks"))).click()
        device.waitForIdle()
        // Verify that the profile shows the display name 'taylor'.
        assertText(device, By.text("taylor"), "taylor")
        // Verify that the profile shows the status 'Away'.
        assertText(device, By.text("Away"), "Away")
        // Verify that the profile shows the position 'Senior Android Dev at Openlane'.
        assertText(device, By.text("Senior Android Dev at Openlane"), "Senior Android Dev at Openlane")
    }
}
