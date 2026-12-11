from machine import Pin, ADC
import time


# Configuration des broches
segment_blink = Pin(15, Pin.OUT)
segment_button = Pin(14, Pin.OUT)
button = Pin(13, Pin.IN)
pot = ADC(Pin(26))  # potentiomètre


# Variables pour gérer le clignotement
blink_state = False
last_blink_time = time.ticks_ms()
blink_interval = 200  # ms


# Variables pour lecture du potentiomètre
last_pot_read = time.ticks_ms()  #
pot_interval = 5000  # 5 secondes


while True:
   current_time = time.ticks_ms()


   if button.value():
       # Vérifier si on doit changer l'état du clignotement
       if time.ticks_diff(current_time, last_blink_time) > blink_interval:
           blink_state = not blink_state  # inverse l'état
           segment_blink.value(blink_state)
           last_blink_time = current_time
       segment_button.value(1)  # on allume éventuellement ce segment aussi
   else:
       segment_blink.value(0)  # on éteint le segment si bouton relâché
       segment_button.value(0)
       blink_state = False  # remise à zéro de l'état de clignotement


   # Lecture du potentiomètre toutes les 5 secondes
   if time.ticks_diff(current_time, last_pot_read) >= pot_interval:
       pot_value = pot.read_u16()  # Valeur entre 0 et 65535
       print("Valeur potentiomètre :", pot_value)
       last_pot_read = current_time


   time.sleep(0.05)  # Petite pause pour fluidité (50 ms)