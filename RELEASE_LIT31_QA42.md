# LIT 3.1 / video sprite release candidate QA42

This branch is an overlay of the current installed full-quality mod source onto the main baseline 9e9e5a0185e1c82ab1a1fd43c5c5c53801037781. It preserves the December 31 approved literary/script revisions, original native sprite registrations, CG and camp path corrections, and graphics settings. Existing runtime assets, original game files and audio are not repackaged into source control: this repository has historically excluded supplied media. Apply the source and new assets over the full current mod, not over a bare checkout. Do not mix with other mods.

## Animation availability

* 2B: 11 real live states, 28 desktop graph directions.
* 9S: 14 real live states, 44 desktop graph directions.
* A2: 8 real live states, 12 desktop graph directions.
* 6O: all 9 live states, 4 of 20 authored desktop directions. The remaining 16 use the target live loop, or native static fallback when motion is disabled/unavailable. No new or synthesized transition clips were substituted.
* Four character graphs use separate video channels. Графика controls the native/animated sprite toggle and desktop video transitions independently. Mobile transitions are disabled by default.
* A separate compact mobile package (not the full desktop overlay) includes only verified live loops, no bridge videos. Do not apply desktop video resources to a mobile installation.

Portable QA42 desktop SHA-256 9fd0df5aa4ab9b3ec97c6195e6869963a5c9af16494f9a25202642baff06d3c2 (292,255,206 bytes); compact mobile SHA-256 8e041f6ad6045becfc91f264a11d00c7f77dfef99852150c9d2a2aa1dd059daa (210,612,634 bytes). QA42 adds only verified 6O media/runtime to exact QA41 portable archives.

AMCC static scan on portable builds: both desktop and mobile 0 CRITICAL / 0 ERROR / 0 WARNING for Windows, Android, iOS. UNVERIFIED denotes unavailable physical-device verification or optional paths/bridge files; physical iOS/Android execution is not certified.

No audio resources are added or changed. No generated test harness, caches, personal account artifacts, or raw video-generator assets are included.
