import sys
import math

print("Inserici i tuoi voti per calcolarne la media e sapere \n\
quali voti devi prendere per la meda successiva")

voti= input("\ninserisci i voti separati da virgole senza spazi esempio:\
\n6,7.5,6.75,8,9.5  (non mettere la virgola finale)\n")

try:
   voti_str = voti.split(',')
except:
   sys.exit("Qalcosa è andato storto, prova ad inserire\n            numeri separati da virgole")

voti = []

for x in voti_str:
   try:
      x = float(x)
      voti.append(x)
   except:
      sys.exit("Qalcosa è andato storto, prova ad inserire numeri")

def media_voti(l):
   somma = 0
   for x in l:
      somma += x
   return somma / len(l)

media = media_voti(voti)
print(f"\nla tua media è {media}\n")

risposta = input("vuoi sapere i voti da prendere per raggiungere la media successiva??\nScrivi si per accettare\
 o qualcos'altro per rifiutare:  ")
if risposta.lower() == "si":

   if media >= 6:
      print(f"\nmedia desiderata = {int(media)+1}\n")
   else:
      print("\ndato che la media è insufficente\nmedia desiderata = 6\n")
      
   print("Tra le parentesi graffe trverai il voto da prendere e dopo i due punti\ntroverai\
qunte troverai volte dovrai prendere quel voto")

   def voti_per_raggiungere_media(voti, voto_massimo_possibile=10):
      S = sum(voti)
      n = len(voti)
      media_attuale = S / n
    
      # Prossima media: se media < 6 → puntiamo a 6, altrimenti arrotondiamo per eccesso
      if media_attuale < 6:
         prossima_media = 6
      else:
         prossima_media = math.ceil(media_attuale)
         # Se è già un numero intero, punta alla media successiva
         if prossima_media == media_attuale:
            prossima_media += 1

      risultati = {}
      for x in range(math.ceil(media_attuale) + 1, voto_massimo_possibile + 1):
         numeratore = n * prossima_media - S
         denominatore = x - prossima_media
         if denominatore > 0:
            k = math.ceil(numeratore / denominatore)
            if k > 0:
               risultati[x] = k

      return risultati

   print(voti_per_raggiungere_media(voti))
   
else:
   print("Hai rifutato")
