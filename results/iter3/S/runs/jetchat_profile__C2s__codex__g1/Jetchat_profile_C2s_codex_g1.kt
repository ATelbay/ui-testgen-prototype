package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

/** Generated from Test IR, scenario jetchat_profile. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_profile_C2s_codex_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the navigation drawer.
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.desc("Open navigation drawer")))
        device.waitForIdle()
        // Open Taylor Brooks’s profile from Recent Profiles.
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.text("Taylor Brooks")))
        device.waitForIdle()
        // [E1] Verify that the profile shows the display name taylor.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("taylor").clazz("android.widget.TextView").hasParent(By.clazz("android.widget.ScrollView").hasDescendant(By.text("Display name"))))
        // [E2] Verify that the profile shows the status Away.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Away").clazz("android.widget.TextView").hasParent(By.clazz("android.widget.ScrollView").hasDescendant(By.text("Status"))))
        // [E3] Verify that Taylor Brooks’s profile shows the position Senior Android Dev at Openlane.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Senior Android Dev at Openlane").clazz("android.widget.TextView").hasParent(By.clazz("android.widget.ScrollView").hasDescendant(By.text("Taylor Brooks"))))
    }
}
