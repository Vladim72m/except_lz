from obrabotka import AnalizCSV

if __name__ == "__main__":
    analizator = AnalizCSV("var5.csv")
    df = analizator.process()
