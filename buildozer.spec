[app]
title = Shadd Altayaf
package.name = shaddaltayaf
package.domain = org.altayaf
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
version = 1.0.3
requirements = python3,kivy==2.3.0,telethon,requests,cryptography,openssl,certifi
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,ACCESS_NETWORK_STATE,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.api = 33
android.minapi = 21
android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
