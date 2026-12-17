plugins {
    id("com.android.application")
}

android {
    namespace = "org.uitestgen.harness"
    compileSdk = 37
    compileSdkMinor = 2

    defaultConfig {
        applicationId = "org.uitestgen.harness"
        minSdk = 26
        targetSdk = 37
        versionCode = 1
        versionName = "0.2.0"
        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

dependencies {
    // Versions are fixed for reproducibility (same as the compose-samples catalog).
    androidTestImplementation("androidx.test:runner:1.7.0")
    androidTestImplementation("androidx.test:core:1.7.0")
    androidTestImplementation("androidx.test.ext:junit:1.3.0")
    androidTestImplementation("androidx.test.uiautomator:uiautomator:2.4.1")
    androidTestImplementation("junit:junit:4.13.2")
}
