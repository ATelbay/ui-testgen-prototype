package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Jetchat_profile_A_codex_g1 {
    @Test
    fun opensTaylorBrooksProfileFromRecentProfiles() {
        val packageName = "com.example.compose.jetchat"
        val device = AppLauncher.launch(packageName)

        UiChecks.one(device, By.pkg(packageName).desc("Open navigation drawer")).click()
        UiChecks.assertVisible(device, By.pkg(packageName).text("Recent Profiles"))
        val taylorRow = By.pkg(packageName).clickable(true)
            .hasChild(By.text("Taylor Brooks"))
        UiChecks.one(device, taylorRow).click()

        UiChecks.assertVisible(device, By.pkg(packageName).text("taylor"))
        UiChecks.assertVisible(device, By.pkg(packageName).text("Away"))
        UiChecks.assertVisible(device, By.pkg(packageName).text("Senior Android Dev at Openlane"))
    }
}
