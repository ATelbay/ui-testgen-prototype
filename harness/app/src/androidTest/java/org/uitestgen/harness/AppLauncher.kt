package org.uitestgen.harness

import android.content.Intent
import androidx.test.platform.app.InstrumentationRegistry
import androidx.test.uiautomator.By
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.Until

/**
 * Starts an installed app in a fresh task and waits until its window is shown.
 * Shared by all generated and hand-written tests; app data is cleared by the
 * runner (`pm clear`) before each test run, not here.
 */
object AppLauncher {
    const val LAUNCH_TIMEOUT_MS = 10_000L

    fun launch(packageName: String): UiDevice {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val device = UiDevice.getInstance(instrumentation)
        device.pressHome()
        val context = instrumentation.context
        val intent = context.packageManager.getLaunchIntentForPackage(packageName)
            ?: error("No launch intent for $packageName; is the app installed?")
        intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TASK)
        context.startActivity(intent)
        check(device.wait(Until.hasObject(By.pkg(packageName).depth(0)), LAUNCH_TIMEOUT_MS)) {
            "$packageName did not appear within $LAUNCH_TIMEOUT_MS ms"
        }
        device.waitForIdle()
        return device
    }
}
