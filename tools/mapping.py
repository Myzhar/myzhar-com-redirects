# Old myzhar.com path (under /blog/) -> new myzhar.tech path.
# None means "no related page": the visitor goes to myzhar.tech/<old path>,
# where the 404 page searches the site for the words in the old address.
V1="/projects/myzharbot/myzharbot-v1/"; V2="/projects/myzharbot/myzharbot-v2/"
V3="/projects/myzharbot/myzharbot-v3/"; V4="/projects/myzharbot/myzharbot-v4/"
V5="/projects/myzharbot/myzharbot-v5/"; MB="/projects/myzharbot/"
GTC15="/events/2015/gtc-2015/"; MF14="/events/2014/maker-faire-rome-2014/"
MF15="/events/2015/maker-faire-rome-2015/"; OR14="/events/2014/officine-robotiche-2014/"
OR15="/events/2015/officine-robotiche-2015/"; RB15="/events/2015/robobusiness-2015/"
FLIR="/tutorials/electronics/flir-lepton-on-jetson/"; PRESS="/about/#press-and-mentions"
M = {
 # sections and pages
 "": "/", "latest-news": "/posts/", "tutorials": "/tutorials/", "gallery": MB,
 "video-gallery": MB, "3d-printing": "/projects/makerworld/",
 "a-new-blog-section-3d-printing": "/projects/makerworld/",
 "success": "/", "terms": "/privacy/", "tag": "/tags/", "category": "/categories/",
 "the-myzharbot-project": MB,
 "the-myzharbot-project/about-myzharbot": MB,
 "the-myzharbot-project/about-myzharbot/myzharbot-around-world": PRESS,
 "the-myzharbot-project/about-myzharbot/supporters": V2 + "#thanks-to-the-supporters",
 "the-myzharbot-project/electronics": MB,
 "the-myzharbot-project/electronics/howto-hacking-jetson-tx1-power-connector": V4 + "#a-robust-power-connection-for-the-jetson-tx1",
 "the-myzharbot-project/electronics/ultrasonic-sensor-using-stm32-microcontrollers": "/tutorials/electronics/ultrasonic-bumper-board/",
 "the-myzharbot-project/mechanics": V3 + "#how-it-was-built",
 "the-myzharbot-project/myzharbot-v3-an-early-working-project": V3,
 "the-myzharbot-project/myzharbot-v4-an-hard-lesson-to-learn": V4,
 "the-myzharbot-project/myzharbot-v5-a-fully-new-project": V5,
 "the-myzharbot-project/software": MB,
 "the-myzharbot-project/software/configuration-nvidia-jetson-tk1": V3,
 "tutorials/tutorial-exponential-weighted-average-good-moving-windows-average": "/tutorials/electronics/exponential-weighted-average/",
 "tutorials/tutorial-nvidia-gpu-cuda-compute-capability": "/tutorials/cuda/cuda-compute-capability/",
 "tutorials/tutorial-opencv-ball-tracker-using-kalman-filter": "/tutorials/opencv/opencv-kalman-ball-tracker/",
 "gallery/myzharbot-2-0-assembling": V2,
 "gallery/myzharbot-at-gtc2015-conference": GTC15,
 "gallery/myzharbot-v3-1-1-nvidia-jetson-tk1-assembled-powered": V3,
 "gallery/myzharbot-v3-1-rendering-reality": V3,
 "gallery/rendering-myzharbot-v3-1-1-nvidia-jetson-tk1-onboard": V3,
 "gallery/rendering-myzharbot-v3-1": V3, "gallery/rendering-myzharbot-v3": V3,
 # SmarTC and FLIR
 "smartc-smart-thermal-camera-won-flir-lepton3-beaglebone-blue-challenge": "/projects/smartc/",
 "jetson-nano-with-flir-lepton3": FLIR, "jetson-fever-control-application-against-covid19": FLIR,
 # events
 "maker-faire-2014-rome": MF14, "ready-maker-faire-european-edition-2014": MF14,
 "can-officially-meet-myzharbot-european-maker-faire-october": MF14,
 "a-few-shots-from-makerfaire-2015-european-edition": MF15,
 "myzharbot-officine-robotiche-2014-rome": OR14, "officine-robotiche-2015-is-ready-to-start": OR15,
 "first-day-gtc2015-five-videos-about-myzharbot-demoing-at-nvidias-boot": GTC15,
 "gtc2015-is-over-myzharbot-is-back-to-italy": GTC15,
 "myzharbot-at-gtc2015-on-the-taiwanese-tv": GTC15, "myzharbot-at-gtc2015-thanks-to-nvidia": GTC15,
 "myzharbot-is-flying-to-san-jose-to-meet-nvidia": GTC15,
 "myzharbot-at-robobusiness-2015": RB15, "robobusiness-2015-program": RB15,
 "a-talk-about-myzharbot-at-robobusiness-2015-in-milan": RB15,
 # MyzharBot v4
 "road-to-myzharbot-v4": V4, "myzharbot-v4-from-virtual-to-real-work-in-progress-for-makerfaire-rome-2015": V4,
 "howto-hack-jetson-tx1-power-connector": V4 + "#a-robust-power-connection-for-the-jetson-tx1",
 "nvidia-jetson-tx1-devkit-is-here-and-its-a-monster": V4,
 "what-is-missing-in-myzharbot-to-be-a-perfect-outdoor-robot": V4,
 # MyzharBot v3 (Jetson TK1, 3D sensors, ROS)
 "myzharbot-v3-moves-first-steps": V3, "the-new-chassis-is-arrived-myzharbot-v3-1-is-coming": V3,
 "where-is-myzharbot-v3-now": V3, "new-basis-and-selfmade-spacers-for-the-tracks-of-myzharbot-v3": V3,
 "myzharbot-now-full-cuda-power-nvidia-jetson-tk1": V3, "nvidia-jetson-tk1-happy-inside-sandwich": V3,
 "new-photo-gallery-nvidia-jetson-tk1-mounted-powered": V3, "new-rendering-myzharbot-nvidia-jetson-tk1-protection": V3,
 "a-new-image-gallery-about-myzharbot-3d-rendering": V3, "new-photo-gallery-rendering-reality": V3,
 "asus-xtion-pro-live-first-test": V3 + "#seeing-in-3d", "asus-xtion-pro-live-mounted-with-a-3d-printed-support": V3 + "#seeing-in-3d",
 "asus-xtion-pro-live-3d-rgb-d-2d-laserscan-simulation": V3 + "#seeing-in-3d", "asus-xtion-pro-added-ros-nvidia-jetson-tk1": V3 + "#seeing-in-3d",
 "ros-myzharbot-virtual-model-asus-xtion-pro-live": V3 + "#seeing-in-3d", "myzharbot-will-see-3d": V3 + "#seeing-in-3d",
 "works-rgb-d-goes": V3 + "#seeing-in-3d",
 "guide-configure-nvidia-jetson-tk1-updated": V3, "the-guide-to-configure-nvidia-jetson-tk1-has-been-update": V3,
 # MyzharBot v2 (crowdfunding, RoboController v2, Qt framework)
 "myzharbot-is-on-technofunding-com": V2, "myzharbot-project-almost-funded-on-technofunding": V2,
 "a-surprising-email-from-technofunding": V2, "robocontroller-v2-board-technofunding": V2,
 "new-clientserver-architecture-development": V2, "video-server-using-multicast-finally-working": V2,
 "myzharbot-got-eye-robotgui-got-video": V2,
 # MyzharBot v1
 "welcome-myzharbot-website": V1, "new-born-new-myzhar-com-domain": V1,
 # ultrasonic sensors
 "test-of-the-integration-of-ultrasonic-bumper-with-ros-framework": "/tutorials/electronics/ultrasonic-bumper-board/",
 "firmware-for-sonar-board-ready": "/tutorials/electronics/ultrasonic-bumper-board/",
 # press and generic MyzharBot pages
 "interview-myzharbot-radio-stonata": PRESS,
 "myzharbot-one-10-winners-first-beaglebone-black-case-contest-adafruit": PRESS,
 "myzharbot-one-three-finalists-6th-kublai-award": PRESS,
 "build-myzharbot-get-started": MB, "myzharbot-software-code-github": MB,
 "do-you-have-a-question-about-myzharbot": "/contact/",
}
M["new-tutorial-exponential-weighted-average"] = "/tutorials/electronics/exponential-weighted-average/"
M["the-myzharbot-project/mechanics/myzharbot-v3-1-3d-printes-asus-xtion-pro-support"] = V3 + "#seeing-in-3d"
M["the-myzharbot-project/mechanics/myzharbot-v3-1-chassis-and-tracks"] = V3 + "#how-it-was-built"
M["the-myzharbot-project/mechanics/myzharbot-v3-1-chassis-mechanical-drawings"] = V3 + "#how-it-was-built"
for y in range(2012, 2021): M[str(y)] = "/posts/"
M["author"] = "/about/"
# Power Distribution board (v1.0 PCB, described on the MyzharBot v1 page)
PWR = V1 + "#from-perfboard-to-pcb"
M["the-myzharbot-project/electronics/power-distribution-board-v1-0"] = PWR
M["electronics/power-distribution-board-v1-0"] = PWR
M["power-distribution-board-sent-pcb-service"] = PWR
M["power-distribution-filtering-board-ready-work"] = PWR
# Old category paths without the "the-myzharbot-project/" prefix
M["electronics"] = MB
M["mechanics"] = V3 + "#how-it-was-built"
M["software"] = MB

# Old addresses outside /blog/ whose page exists on myzhar.tech under the same name
ROOT = {"about": "/about/", "projects": "/projects/", "tutorials": "/tutorials/",
        "events": "/events/", "contact": "/contact/", "contacts": "/contact/",
        "privacy": "/privacy/", "posts": "/posts/", "tags": "/tags/", "categories": "/categories/"}

# Missing addresses found in GoatCounter ("not found" events), December 2026
INEMO = V3 + "#the-imu-inemo-challenge"
M["rosinemo-m1-discovery-node-working"] = INEMO
M["ros-node-inemo-m1-discovery-almost-done"] = INEMO
M["ros-section-updated-node-drive-imu-inemo-m1-discovery"] = INEMO
M["myzharbot-chosen-inemo-challenge"] = INEMO
M["ros-packages-renamed-according-to-a-new-name-convention"] = V3 + "#software-overhaul-embracing-ros"
M["new-website-section-dedicated-ros"] = "/tutorials/ros2/"
M["added-the-electronics-section"] = "/tutorials/electronics/"
M["added-mechanics-section"] = V3 + "#how-it-was-built"
M["added-guide-compile-openni2-nvidia-jetson-tk1"] = V3 + "#seeing-in-3d"
M["nvidia-jetson-orin-nano"] = "/posts/jetson_orin_nano_2_announced/"
# Photo attachment pages from 30 April 2015 (RoboBusiness 2015 in Milan)
M["wpid-20150430_160212-jpg"] = RB15
M["wpid-20150430_103314-jpg"] = RB15

# Missing addresses found in GoatCounter ("not found" events), 29 December 2026
M["wpid-20150430_171918-jpg"] = RB15
M["android-development-has-started"] = V2 + "#software-development"
M["jetson-xavier-and-nvidia-continues-to-surprise-the-world"] = V5 + "#the-starting-points-2021"
M["nvidia-xavier-nx"] = V5 + "#the-starting-points-2021"
