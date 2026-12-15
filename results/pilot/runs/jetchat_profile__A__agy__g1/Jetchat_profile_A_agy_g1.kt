package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Jetchat_profile_A_agy_g1 {

    @Test
    fun openTaylorBrooksProfileFromNavigationDrawer() {
        val device = AppLauncher.launch(PACKAGE_NAME)

        // Open the navigation drawer
        UiChecks.one(device, By.desc("Open navigation drawer"), TIMEOUT_MS).click()
        UiChecks.assertVisible(device, By.text("Recent Profiles"), TIMEOUT_MS)

        // Open Taylor Brooks's profile from the 'Recent Profiles' section
        UiChecks.one(
            device,
            By.clickable(true).hasDescendant(By.text("Taylor Brooks")),
            TIMEOUT_MS
        ).click()

        // Verify expected profile details
        UiChecks.assertVisible(device, By.text("Display name"), TIMEOUT_MS)
        UiChecks.assertVisible(device, By.text("taylor"), TIMEOUT_MS)
        UiChecks.assertVisible(device, By.text("Status"), TIMEOUT_MS)
        UiChecks.assertVisible(device, By.text("Away"), TIMEOUT_MS)
        UiChecks.assertVisible(device, By.text("Senior Android Dev at Openlane"), TIMEOUT_MS)
    }

    companion object {
        private const val PACKAGE_NAME = "com.example.compose.jetchat"
        private const val TIMEOUT_MS = 10_000L
    }
}
