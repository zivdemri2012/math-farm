# חוות המתמטיקה: האתר בתשלום

לומדת מתמטיקה לכיתה ז'. נרשמים, משלמים פעם אחת, והלומדה נפתחת לחשבון ששילם.

## מה יש כאן

| תיקייה | מה בפנים |
|---|---|
| `public/` | דף הבית, הרשמה, כניסה, תשלום, חשבון, תנאים וניהול |
| `public/app/` | הלומדה. השרת שולח אותה רק לחשבון ששילם |
| `worker/` | השרת: חשבונות, תשלום, כניסה עם Google ו-Microsoft |
| `lesson/` | המקור של הלומדה. `npm run build` בונה ממנו את `public/app` |
| `test/` | בדיקה של כל האתר עם PayPal ו-Google מדומים: `npm test` (צריך Playwright) |

## העלאה לאוויר

1. **Cloudflare**: פותחים חשבון חינמי, נכנסים ל-Workers & Pages, יוצרים Worker מתוך הריפו הזה ובוחרים את הענף. שם ה-Worker הוא `math-farm`. מעכשיו כל שינוי בריפו עולה לבד.
2. **ערכים וסודות**: ב-Worker, תחת Settings ואז Variables and Secrets. סודות מזינים רק שם, אף פעם לא בריפו.

| שם | סוג | מה זה |
|---|---|---|
| `PAYPAL_CLIENT_ID`, `PAYPAL_SECRET` | Secret | המפתחות מ-developer.paypal.com |
| `ADMIN_KEY` | Secret | סיסמה ארוכה לדף `/admin`, לפחות 12 תווים |
| `GOOGLE_CLIENT_ID`, `GOOGLE_SECRET` | Secret | לא חובה. בלעדיהם הכפתור של Google לא מופיע |
| `MICROSOFT_CLIENT_ID`, `MICROSOFT_SECRET` | Secret | לא חובה. בלעדיהם הכפתור של Microsoft לא מופיע |
| `OWNER_NAME`, `OWNER_CONTACT` | Text | שם העסק ודרך ליצירת קשר. בלעדיהם אי אפשר לגבות כסף אמיתי |
| `PAYPAL_ENV` | Text | `live` פותח תשלומים אמיתיים. בלי זה האתר במצב ניסיון |

3. **PayPal**: מוסיפים Webhook לכתובת `https://<האתר>/api/paypal` עם האירועים `PAYMENT.CAPTURE.COMPLETED`, `PAYMENT.CAPTURE.REFUNDED` ו-`PAYMENT.CAPTURE.REVERSED`. כך החזר כספי סוגר את החשבון לבד.
4. **Google**: ב-Google Cloud Console יוצרים OAuth client מסוג Web application, עם כתובת החזרה `https://<האתר>/api/oauth/google/back`.
5. **Microsoft**: ב-Entra יוצרים App registration לחשבונות מכל סוג, עם כתובת החזרה `https://<האתר>/api/oauth/microsoft/back`.
6. לפני המכירה: הופכים את הריפו לפרטי וסוגרים את GitHub Pages, אחרת הלומדה נשארת פתוחה לכולם.

חשבונות שנפתחו במצב ניסיון נסגרים לבד כשעוברים ל-`live`. חשבונות שנפתחו עם קוד מתנה נשארים.

## איך מונעים שיתוף

- כל קובץ של הלומדה נשלח רק לחשבון ששילם ומחובר.
- מכשיר אחד בכל פעם. כניסה ממכשיר חדש מוציאה את הקודם.
- עד 3 מכשירים ב-30 יום. אפשר לאפס בדף `/admin`.
- שם המשתמש מופיע בתוך הלומדה.

מי ששילם ויש לו ידע טכני עדיין יכול להעתיק את מה שהדפדפן שלו מציג. את זה אף אתר לא מונע לגמרי.
