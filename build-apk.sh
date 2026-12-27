set -e
SDK=${ANDROID_HOME:?}
BT=$(ls -d $SDK/build-tools/* 2>/dev/null | sort -V | tail -1); JAR=$(ls $SDK/platforms/*/android.jar | sort -V | tail -1)
export PATH="$BT:$PATH"
R=${GITHUB_REPOSITORY:?}; O=${R%/*}
rm -rf out; mkdir -p out/res/drawable out/cls
cp icon-192.png out/res/drawable/icon.png
sed "s#__URL__#https://${O,,}.github.io/${R#*/}/#" MainActivity.java > out/MainActivity.java
aapt2 compile --dir out/res -o out/res.zip
aapt2 link -I $JAR --manifest AndroidManifest.xml -o out/base.apk out/res.zip
javac -source 8 -target 8 -classpath $JAR -d out/cls out/MainActivity.java
if command -v d8 >/dev/null; then d8 --lib $JAR --output out out/cls/app/regintel/*.class; else dalvik-exchange --dex --output=out/classes.dex out/cls; fi
zip -qj out/base.apk out/classes.dex
zipalign -f 4 out/base.apk out/aligned.apk
keytool -genkeypair -keystore out/k -storepass android -keypass android -alias k -keyalg RSA -validity 10000 -dname CN=RegIntel
apksigner sign --ks out/k --ks-pass pass:android --out reg-intel.apk out/aligned.apk
