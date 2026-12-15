// Minimal Android project that compiles and runs generated UIAutomator tests
// against an app installed separately on the device (black-box testing).
pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "uitestgen-harness"
include(":app")
