# Football ROI PRO – стартов пакет

Това е начален уеб проект, не завършено Android приложение. След публикуване може да се отвори от Android и да се добави към началния екран.

## Какво има в пакета
- Flask backend с `/api/status` и `/api/fixtures`
- Начален мобилен интерфейс
- API ключът се чете само от променливата на средата `APIFOOTBALL_KEY`
- Render конфигурация за публикуване

## Важно
Този начален пакет още НЕ изчислява надежден ROI, Value Bet или прогнози за голове/удари. Преди такива функции трябва да добавим статистическите endpoints, история на прогнозите, проверка на наличността на Bet365 и Winbet, backtesting и калибриране. Не поставяйте API ключа в GitHub, HTML или чат.

## Стартиране локално
`pip install -r requirements.txt`
`APIFOOTBALL_KEY=вашият_ключ gunicorn --chdir backend app:app`

## Публикуване
Качи файловете в GitHub и свържи хранилището с Render. В Render добави `APIFOOTBALL_KEY` в Environment като Secret.
