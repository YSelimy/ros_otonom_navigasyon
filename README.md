# ROS 1 TurtleBot3 Otonom Navigasyon (Autonomous Navigation)

Bu proje, ROS 1 (Noetic) üzerinde Gazebo simülasyon ortamı kullanılarak TurtleBot3 (Waffle modeli) için geliştirilmiş otonom navigasyon sistemini içermektedir. 
SLAM ile haritası çıkarılmış bir ortamda, robotun dinamik engellerden kaçarak (DWA Local Planner) belirlenen çoklu koordinatlara (X, Y, W) otonom olarak gitmesini sağlayan 
Action Server ve Publisher tabanlı iki farklı Python düğümü (node) sunmaktadır.

# Dosya Yapısı

* `src/coklu_hedef.py`: Action Server (`move_base`) kullanarak hedefleri sırayla robota ileten, geri bildirim (feedback) alan ve dinamik hata yönetimi yapan gelişmiş Python betiği.
* `src/basit_hedef.py`: `/move_base_simple/goal` topiğine doğrudan `PoseStamped` mesajları basarak tek yönlü haberleşme kuran temel hedef betiği.
* `maps/`: Gazebo ortamında çıkarılmış 2D Lidar haritası (`.pgm` ve `.yaml`).

#  Kurulum ve Gereksinimler

Projeyi çalıştırmak için Ubuntu 20.04 ve ROS Noetic kurulu olmalıdır. Ayrıca aşağıdaki ROS paketlerinin sisteminizde yüklü olması gerekmektedir:

```bash
sudo apt-get install ros-noetic-turtlebot3
sudo apt-get install ros-noetic-turtlebot3-msgs
sudo apt-get install ros-noetic-turtlebot3-simulations
sudo apt-get install ros-noetic-turtlebot3-navigation
sudo apt-get install ros-noetic-dwa-local-planner

#Çalışma alanınıza (workspace) projeyi klonlayın ve derleyin:

''bash

cd ~/catkin_ws/src
git clone [https://github.com/KULLANICI_ADIN/otonom_navigasyon.git](https://github.com/KULLANICI_ADIN/otonom_navigasyon.git)
cd ~/catkin_ws
catkin_make
source devel/setup.bash

#TurtleBot3 Waffle modelini Gazebo dünyasında başlatın:
Bash

export TURTLEBOT3_MODEL=waffle
roslaunch turtlebot3_gazebo turtlebot3_world.launch
Navigasyon Sistemini ve Haritayı Yükleyin:
Yeni bir terminalde navigasyon yığınını (move_base, amcl) başlatın. (Harita yolu paket içindeki maps klasörüne göre verilmelidir).
Bash

export TURTLEBOT3_MODEL=waffle
roslaunch turtlebot3_navigation turtlebot3_navigation.launch map_file:=$HOME/catkin_ws/src/otonom_navigasyon/maps/turtle3harita.yaml

#Başlangıç Konumunu Belirleme:
Otomatik açılan RViz arayüzünde üst menüden 2D Pose Estimate aracını seçerek robotun haritadaki başlangıç konumunu ve yönelimini belirleyin. (duvarlar eşleşmelidir).

#Otonom Navigasyon Düğümünü Çalıştırın:
Kodların bulunduğu klasörde Python dosyalarına çalıştırma yetkisi verin ve hedeflere giden kodu başlatın:
Bash

roscd otonom_navigasyon/src
chmod +x coklu_hedef.py
rosrun otonom_navigasyon coklu_hedef.py

Hedef koordinatlarını kendi haritanıza göre .py dosyalarındaki hedefler listesi içerisinden güncelleyebilirsiniz.



