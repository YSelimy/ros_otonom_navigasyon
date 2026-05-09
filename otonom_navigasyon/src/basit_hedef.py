#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import PoseStamped

def basit_hedef_gonder():
    # Düğümü başlat
    rospy.init_node('basit_coklu_hedef')
    
    # /move_base_simple/goal kanalına (topic) yayın yapacak Publisher'ı oluştur
    pub = rospy.Publisher('/move_base_simple/goal', PoseStamped, queue_size=10)
    
    # Publisher'ın ROS ağına kayıt olması için kısa bir süre bekle
    rospy.sleep(1)
    
    # Hedefler (X, Y, W)
    hedefler = [
        (1.0, 1.0, 1.0),
        (2.0, -1.0, 1.0),
        (0.5, -2.0, 1.0),
        (-1, 1, 1.0),
        (1.75, 1.5, 1.0)
    ]

    for indeks, hedef in enumerate(hedefler):
        x, y, w = hedef
        
        # Gönderilecek mesaj tipini (PoseStamped) oluştur ve içini doldur
        msg = PoseStamped()
        msg.header.frame_id = "map"
        msg.header.stamp = rospy.Time.now()
        
        msg.pose.position.x = x
        msg.pose.position.y = y
        msg.pose.orientation.w = w
        
        rospy.loginfo("Hedef %d gönderiliyor... (X: %.2f, Y: %.2f)", (indeks + 1), x, y)
        
        # Hedefi kanala bas (RViz'den tıklamakla aynı işlem)
        pub.publish(msg)
        
        # Robotun hedefe varması için ona zaman tanı (Örn: 20 saniye)
        # Robotun hızına ve mesafeye göre bu süreyi artırıp azaltabilirsin.
        rospy.loginfo("Robotun hedefe gitmesi için 20 saniye bekleniyor...")
        rospy.sleep(15)

    rospy.loginfo("Tüm hedefler kanala gönderildi.")

if __name__ == '__main__':
    try:
        basit_hedef_gonder()
    except rospy.ROSInterruptException:
        pass


