import random
import time

# הגדרת האפשרויות והחוקים (מי מנצח את מי)
gameRules = {
    "אבן": "מספריים",    # אבן מנצחת מספריים
    "נייר": "אבן",       # נייר מנצח אבן
    "מספריים": "נייר"    # מספריים מנצחים נייר
}

# רשימה פשוטה בשביל הבחירה של המחשב
options = ["אבן", "נייר", "מספריים"]

# הפונקציה המרכזית שמריצה את המשחק
def playRockPaperScissors(playerChoice):
    # המחשב בוחר באקראי
    computerChoice = random.choice(options)

    print("--- סיבוב חדש ---")
    print(f"בחרת: {playerChoice}")
    print(f"המחשב בחר: {computerChoice}")

    # בדיקה 1: האם זה תיקו?
    if playerChoice == computerChoice:
        print("תוצאה: תיקו! שניכם בחרתם באותו הדבר.")

    # בדיקה 2: האם השחקן ניצח?
    # אנחנו בודקים בטבלה שלנו אם הבחירה של השחקן היא זו שמנצחת את בחירת המחשב
    elif gameRules.get(playerChoice) == computerChoice:
        print(f"תוצאה: ניצחת! {playerChoice} מנצח את {computerChoice}")

    # בדיקה 3: אם זה לא תיקו ולא ניצחת, אז המחשב ניצח
    else:
        print(f"תוצאה: הפסדת... {computerChoice} מנצח את {playerChoice}")

    print("------------------")

# דוגמאות להפעלה (כאן אתה מריץ את המשחק):
# אתה יכול לקרוא לפונקציה הזו מתי שתרצה, למשל כשלוחצים על כפתור
time.sleep(1) # מחכה 1 שניות לפני ההפעלה הראשונה
print("בוא נשחק אבן, נייר ומספריים!")
playRockPaperScissors("אבן")
playRockPaperScissors("נייר")
playRockPaperScissors("מספריים")

# נסה לשנות את הבחירה שלך וריץ את התא כדי לשחק שוב!
