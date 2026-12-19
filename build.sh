#!/bin/bash
set -eu
BT=${BT:-$ANDROID_HOME/build-tools/35.0.0}
JAR=${JAR:-$ANDROID_HOME/platforms/android-35/android.jar}
mkdir -p out/classes
"$BT/aapt" package -f -M AndroidManifest.xml -S res -A assets -I "$JAR" -F out/base.apk
if test -n "${ECJ:-}"; then
 java -jar "$ECJ" -proc:none -1.8 -classpath "$JAR" -d out/classes Main.java
else
 javac --release 8 -classpath "$JAR" -d out/classes Main.java
fi
"$BT/d8" --lib "$JAR" --min-api 26 --output out $(find out/classes -name '*.class')
(cd out && "$BT/aapt" add base.apk classes.dex)
"$BT/zipalign" -f 4 out/base.apk out/aligned.apk
if [ ! -f out/debug.jks ]; then
 keytool -genkeypair -keystore out/debug.jks -alias androiddebugkey -storepass android -keypass android -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Android Debug"
fi
"$BT/apksigner" sign --ks out/debug.jks --ks-pass pass:android --out CASN2026Tracker.apk out/aligned.apk
"$BT/apksigner" verify --verbose CASN2026Tracker.apk
