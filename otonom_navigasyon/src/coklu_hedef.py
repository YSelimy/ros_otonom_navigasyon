#!/usr/bin/env python3
import rospy
import actionlib
from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal

def coklu_hedef_gonder():
    rospy.init_node('coklu_hedef_gonderme')
    
    # Rota planlayıcı (move_base) ile iletişim kur
    client = actionlib.SimpleActionClient('move_base', MoveBaseAction)
    rospy.loginfo("move_base sunucusu bekleniyor...")
    client.wait_for_server()
    rospy.loginfo("Sisteme bağlanıldı. Görevler başlıyor!")

    # Gitmek istediğin 5 noktanın (X, Y, W) koordinatları
    hedefler = [
        (1, 1, 1.0),
        (2.0, -1.0, 1.0),
        (0.5, -2.0, 1.0),
        (-1, 1, 1.0),
        (1.75, 1.5, 1.0)
    ]

    for indeks, hedef in enumerate(hedefler):
        x, y, w = hedef
        goal = MoveBaseGoal()
        goal.target_pose.header.frame_id = "map"
        goal.target_pose.header.stamp = rospy.Time.now()

        goal.target_pose.pose.position.x = x
        goal.target_pose.pose.position.y = y
        goal.target_pose.pose.orientation.w = w

        rospy.loginfo("Hedef %d gönderiliyor... (X: %.2f, Y: %.2f)", (indeks + 1), x, y)
        client.send_goal(goal)

        # Hedefe ulaşana kadar bekle
        sonuc_bekle = client.wait_for_result()
        
        if sonuc_bekle and client.get_state() == actionlib.GoalStatus.SUCCEEDED:
            rospy.loginfo("Hedef %d tamamlandı! 1 saniye bekleniyor...", (indeks + 1))
            rospy.sleep(0.5)
        else:
            rospy.logerr("Hedef %d başarısız oldu veya engellendi.", (indeks + 1))
            break

    rospy.loginfo("Bütün görevler bitti.")

if __name__ == '__main__':
    try:
        coklu_hedef_gonder()
    except rospy.ROSInterruptException:
        pass

