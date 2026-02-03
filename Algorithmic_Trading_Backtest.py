# Skriven av Gustav Andersson (20041202-4291) och Philip Sjöqvist (20040420-1477)
# 2025-10-13
# Koden importerar en csv fil och skapar en dataframe av denna, Koden Simulerar
# sedan rikoschett strategin för aktiehandel baserat på datan från csv filen.
# Koden skirver sedan ut resultat i terminalen, sparar resultatet i en textfil och
# plottar ett histogram över resultatet.
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# filename = input('skriv in filnamnet: ')
filename = 'telia.csv'

def readStockData(filename):  # denna funktion läser in aktie datan
    stock = pd.read_csv(filename, sep=';', decimal='.')  # läser in data och säger hur den skall delas upp
    stock = stock.iloc[::-1]  # Vänder ordningen på filen för att gå från "förr till nu"
    stock['Range'] = (stock['Closing price'] - stock['Low price']) / (stock['High price'] - stock['Low price'])  # Ekvationen för range
    stock = stock[['Date', 'Closing price', 'Low price', 'High price', 'Range']]  # tar bort de värden vi inte behöver
    return stock  # detta värde ges när funtionen anropas

def simulateStrategy(stock):
    antalDagar = len(stock)  # för att veta hur många gånger vi ska loopa
    transaction = pd.DataFrame(columns=['Buy', 'Days', 'Sell', 'Gain'])  # Här skall resultatet läggas in
    stängning = stock['Closing price'].to_numpy()  # .to_numpy() tagen från https://www.geeksforgeeks.org/python/pandas-dataframe-to_numpy-convert-dataframe-to-numpy-array/
    rangevariabel = stock['Range'].to_numpy()  # Detta för att göra om till array för att lättare kunna loopa.
    
    for i in range(0, antalDagar - 5):  # skippa 5 sista dagarna då man inte kommer kunna följa reglerna där.
        if rangevariabel[i] <= 0.1:  # Då vill vi köpa
            dagar = 1
            köp = stängning[i]  # sätter köppriset till dagens stängningsvärde
            for k in range(i + 1, i + 6):
                if köp < stängning[k] or k == i + 5:  # När vi vill köpa
                    sälj = stängning[k]  # sätter värdet vi säljer för
                    gain = (sälj - köp) / köp
                    transaction = pd.concat([transaction, pd.DataFrame([{'Buy': köp, 'Days': dagar, 'Sell': sälj, 'Gain': gain}])])
                    # Raden ovan skapar en ny dataframe och kombinerar den med den befintliga och den lärde vi oss från https://www.geeksforgeeks.org/python/pandas-concat-function-in-python/
                    break
                dagar += 1
    
    return transaction
def printAndPlotResult(stock, transaction):
    positiva = (transaction['Gain'] > 0).sum()  # får ut antalet positiva samt negativa värden
    print(f'Totalt antal dagar i data: {len(stock)}')
    print(f'antal rikoschett-lägen: {len(transaction)} ({100 * len(transaction) / len(stock):.2f}%)')  # delar antalet lägen med totala antalet dagar och gör till procent form
    print(f'Genonsnittligt utfall {np.mean(transaction["Gain"]) * 100:.2f}%')
    print(f'Genomsnittlig träffsäkerhet: {100 * positiva / (len(transaction)):.1f}%')  # OBS ej färdig. ska jämföra positiva och negativa värden
    print(f'Genomsnittligt antal dagar i affär: {np.mean(transaction["Days"]):.1f}')
    
    with open('myResult.txt', 'w') as fil:
        fil.write(f'Totalt antal dagar i data: {len(stock)}\n'
                  f'antal rikoschett-lagen: {len(transaction)} ({100 * len(transaction) / len(stock):.2f}%)\n'  # använder a istället för ä då text filen inte kan hantera åäö
                  f'Genonsnittligt utfall {np.mean(transaction["Gain"]) * 100:.2f}%\n'
                  f'Genomsnittlig traffsakerhet: {100 * positiva / (len(transaction)):.1f}%\n'
                  f'Genomsnittligt antal dagar i affar: {np.mean(transaction["Days"]):.1f}\n')  # \n för att gå ner en rad
    
    plt.hist(transaction['Gain'])  # skapar ett histogram med x värden utifrån listan uppdelningar och funktionen np.hist vilket vi hittade i denna länk https://www.geeksforgeeks.org/python/numpy-histogram-method-in-python/
    plt.xlabel('Resultat [%]')
    plt.ylabel('Frekvens')
    plt.title(f'{filename}')
    plt.show()

Istock = readStockData(filename)  # anropar funktionen och sätter den till en variabel för att kunna stoppa in den i nästa funktion
Itransaction = simulateStrategy(Istock)
printAndPlotResult(Istock, Itransaction)