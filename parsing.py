def get_university_name(soup):
    """Извлекает и сокращает название университета из тега <div id='inst_name'>"""
    # Ищем тег <div id='inst_name'>
    name_div = soup.find('div', {'id': 'inst_name'})

    if name_div:
        full_text = name_div.text.strip()

        # Ищем текст в разных типах кавычек
        patterns = [
            r'«([^»]+)»',      # « »
            r'"([^"]+)"',      # " "
            r"'([^']+)'",      # ' '
            r'“([^”]+)”',      # “ ”
        ]

        for pattern in patterns:
            match = re.search(pattern, full_text)
            if match:
                university_full = match.group(1)
                return shorten_university_name(university_full)

        # Если не нашли кавычек, пробуем извлечь из всего текста
        return shorten_university_name(full_text)

    # Если ничего не нашли
    return 'Неизвестный вуз'

def shorten_university_name(full_name):
    """Сокращает полное название университета по списку"""
    # Словарь для сокращений известных вузов
    university_short_names = {
        # Вузы из вашего списка
        'Адыгейский государственный университет': 'АГУ',
        'Адыгейский государственный университет им.': 'АГУ',
        'Адыгейский университет': 'АГУ',

        'Воронежский государственный университет': 'Воронежский ГУ',
        'Воронежский государственный университет им.': 'Воронежский ГУ',

        'Вятский государственный университет': 'Вятский ГУ',
        'Вятский государственный гуманитарный университет': 'Вятский ГУ',

        'Мордовский государственный университет': 'Мордовский ГУ',
        'Мордовский государственный университет им. Н.П. Огарева': 'Мордовский ГУ',
        'Национальный исследовательский Мордовский государственный университет': 'Мордовский ГУ',

        'Северо-Кавказский федеральный университет': 'СКФУ',
        'Северо-Кавказский государственный университет': 'СКФУ',

        'Южный федеральный университет': 'ЮФУ',
        'Южно-федеральный университет': 'ЮФУ',

        'Тольяттинский государственный университет': 'Тольяттинский ГУ',
        'Тольяттинский государственный университет им.': 'Тольяттинский ГУ',

        'Томский государственный университет': 'Томский ГУ',
        'Национальный исследовательский Томский государственный университет': 'Томский ГУ',

        'Тюменский государственный университет': 'Тюменский ГУ',
        'Тюменский государственный университет им.': 'Тюменский ГУ',

        # Другие возможные варианты
        'Кабардино-Балкарский государственный университет': 'КБГУ',
        'Кабардино-Балкарский государственный университет им. Х.М. Бербекова': 'КБГУ',

    }

    # Приводим к нижнему регистру для сравнения
    full_name_lower = full_name.lower()

    # Ищем совпадение в словаре
    for long_name, short_name in university_short_names.items():
        if long_name.lower() in full_name_lower:
            return short_name

    # Если не нашли в списке, проверяем по ключевым словам
    if 'адыгейский' in full_name_lower:
        return 'АГУ'
    elif 'воронежский' in full_name_lower and 'университет' in full_name_lower:
        return 'Воронежский ГУ'
    elif 'вятский' in full_name_lower and 'университет' in full_name_lower:
        return 'Вятский ГУ'
    elif 'мордовский' in full_name_lower and 'университет' in full_name_lower:
        return 'Мордовский ГУ'
    elif 'северо-кавказский' in full_name_lower and 'университет' in full_name_lower:
        return 'СКФУ'
    elif any(word in full_name_lower for word in ['южный федеральный', 'южно-федеральный']):
        return 'ЮФУ'
    elif 'тольяттинский' in full_name_lower and 'университет' in full_name_lower:
        return 'Тольяттинский ГУ'
    elif 'томский' in full_name_lower and 'университет' in full_name_lower:
        return 'Томский ГУ'
    elif 'тюменский' in full_name_lower and 'университет' in full_name_lower:
        return 'Тюменский ГУ'

    # Если не нашли в списке, используем полное название (первые 50 символов)
    # Но сначала пытаемся найти основное название
    words = full_name.split()

    # Ищем "государственный университет" или ключевые слова
    for i in range(len(words) - 1):
        if words[i].lower() in ['государственный', 'гос.', 'гос'] and 'университет' in words[i+1].lower():
            if i > 0:
                return f"{words[i-1]} государственный университет"

    # Ищем просто "университет"
    for i, word in enumerate(words):
        if 'университет' in word.lower():
            if i > 0:
                return f"{words[i-1]} университет"
            else:
                return "Университет"

    # Если ничего не нашли, возвращаем полное название (обрезанное)
    return full_name[:100]

def get_category_from_subsection(soup, table):
    """Определяет категорию по тегу subsection перед таблицей"""
    # Ищем ближайший тег <span class='subsection'> перед таблицей
    prev_elements = table.find_all_previous(['span', 'h3', 'h4', 'div'])

    for elem in prev_elements:
        # Проверяем класс subsection
        if 'class' in elem.attrs and 'subsection' in elem.get('class', []):
            category = elem.text.strip()
            # Стандартизируем названия категорий
            category_upper = category.upper()

            if any(word in category_upper for word in ['ОБРАЗОВАТЕЛЬН', 'ЕГЭ', 'СТУДЕНТ']):
                return 'ОБРАЗОВАТЕЛЬНАЯ ДЕЯТЕЛЬНОСТЬ'
            elif any(word in category_upper for word in ['НАУЧН', 'НИОКР', 'ПУБЛИКАЦ', 'ИССЛЕДОВАН']):
                return 'НАУЧНАЯ ДЕЯТЕЛЬНОСТЬ'
            elif any(word in category_upper for word in ['МЕЖДУНАРОДН', 'ИНОСТРАН', 'ЗАРУБЕЖ']):
                return 'МЕЖДУНАРОДНАЯ ДЕЯТЕЛЬНОСТЬ'
            elif any(word in category_upper for word in ['ФИНАНС', 'ДОХОД', 'БЮДЖЕТ', 'ЭКОНОМИЧ']):
                return 'ФИНАНСОВАЯ ОТЧЕТНОСТЬ'
            elif any(word in category_upper for word in ['СОЦИАЛЬН', 'ЗАРАБОТН', 'ОПЛАТ']):
                return 'СОЦИАЛЬНАЯ ДЕЯТЕЛЬНОСТЬ'
            elif any(word in category_upper for word in ['ИНФРАСТРУКТУР', 'ОБОРУДОВАН', 'ПЛОЩАД', 'КОМПЬЮТЕР']):
                return 'ИНФРАСТРУКТУРА'
            elif any(word in category_upper for word in ['КАДР', 'ПРЕПОДАВАТЕЛ', 'ПРОФЕССОР', 'ППС']):
                return 'КАДРОВЫЙ СОСТАВ'
            else:
                return category_upper

    # Если не нашли subsection, используем резервную логику
    return categorize_by_content(table)

def get_category_from_indicator_name(indicator_text):
    """Определяет категорию по названию показателя (для основной таблицы)"""
    # Извлекаем название категории из текста показателя
    # Пример: "E.1. Образовательная деятельность" -> "Образовательная деятельность"

    # Удаляем код (E.1., E.2. и т.д.)
    cleaned_text = re.sub(r'^E\.\d+\.\s*', '', indicator_text)

    # Берем первое слово или словосочетание до тега <p> или до конца строки
    # Ищем текст до тега <p> или до точки, если нет тега
    if '<p' in cleaned_text:
        category_part = cleaned_text.split('<p')[0].strip()
    else:
        # Берем первое предложение или первые слова
        category_part = cleaned_text.split('.')[0].strip()

    # Удаляем возможные точки в конце
    category_part = category_part.rstrip('.')

    # Стандартизируем категории
    category_upper = category_part.upper()

    if any(word in category_upper for word in ['ОБРАЗОВАТЕЛЬН', 'ЕГЭ', 'СТУДЕНТ']):
        return 'ОБРАЗОВАТЕЛЬНАЯ ДЕЯТЕЛЬНОСТЬ'
    elif any(word in category_upper for word in ['НАУЧН', 'НИОКР', 'ИССЛЕДОВАН']):
        return 'НАУЧНАЯ ДЕЯТЕЛЬНОСТЬ'
    elif any(word in category_upper for word in ['МЕЖДУНАРОДН', 'ИНОСТРАН', 'ЗАРУБЕЖ']):
        return 'МЕЖДУНАРОДНАЯ ДЕЯТЕЛЬНОСТЬ'
    elif any(word in category_upper for word in ['ФИНАНС', 'ДОХОД', 'БЮДЖЕТ', 'ЭКОНОМИЧ']):
        return 'ФИНАНСОВАЯ ОТЧЕТНОСТЬ'
    elif any(word in category_upper for word in ['СОЦИАЛЬН', 'ЗАРАБОТН', 'ОПЛАТ']):
        return 'СОЦИАЛЬНАЯ ДЕЯТЕЛЬНОСТЬ'
    elif any(word in category_upper for word in ['ДОПОЛНИТЕЛЬН', 'ПРОФЕССОР', 'ПРЕПодаватель', 'КАДР']):
        return 'СТРУКТУРА УНИВЕРСИТЕТА'
    else:
        return category_part

def categorize_by_content(table):
    """Определяет категорию по содержимому таблицы"""
    table_text = table.text.upper()

    if any(word in table_text for word in ['ЕГЭ', 'СТУДЕНТ', 'ОБРАЗОВАН', 'МАГИСТРАТУР', 'БАКАЛАВР']):
        return 'ОБРАЗОВАТЕЛЬНАЯ ДЕЯТЕЛЬНОСТЬ'
    elif any(word in table_text for word in ['НАУЧН', 'НИОКР', 'ПУБЛИКАЦ', 'ЦИТИРОВАН', 'ГРАНТ']):
        return 'НАУЧНАЯ ДЕЯТЕЛЬНОСТЬ'
    elif any(word in table_text for word in ['МЕЖДУНАРОДН', 'ИНОСТРАН', 'ЗАРУБЕЖ']):
        return 'МЕЖДУНАРОДНАЯ ДЕЯТЕЛЬНОСТЬ'
    elif any(word in table_text for word in ['ФИНАНС', 'ДОХОД', 'БЮДЖЕТ', 'РУБЛ', 'ТЫС.РУБ']):
        return 'ФИНАНСОВАЯ ОТЧЕТНОСТЬ'
    elif any(word in table_text for word in ['ПЛОЩАД', 'ОБОРУДОВАН', 'КОМПЬЮТЕР', 'БИБЛИОТ']):
        return 'ИНФРАСТРУКТУРА'
    else:
        return 'ДРУГАЯ ДЕЯТЕЛЬНОСТЬ'

def clean_value(value, unit):
    """Очищает значение от единиц измерения"""
    if pd.isna(value) or value is None:
        return '', ''

    value_str = str(value).strip()
    unit_str = str(unit).strip() if unit else ''

    if not value_str:
        return '', unit_str

    # Удаляем HTML-теги
    value_str = re.sub(r'<[^>]+>', '', value_str)

    # Проверяем наличие процента
    if '%' in value_str and unit_str != '%':
        clean_val = re.sub(r'\s*%\s*', '', value_str)
        return clean_val, '%'

    # Проверяем другие единицы измерения
    common_units = ['%', 'тыс.руб.', 'м²', 'м<sup>2</sup>', 'ед.', 'человек', 'балл']

    for common_unit in common_units:
        if common_unit in value_str:
            clean_val = value_str.replace(common_unit, '').strip()
            if common_unit == 'м<sup>2</sup>':
                common_unit = 'м²'
            return clean_val, common_unit

    return value_str, unit_str

def convert_to_russian_format(value):
    """Преобразует число в русский формат (заменяет точку на запятую)"""
    if pd.isna(value) or value == '' or value is None:
        return value

    value_str = str(value).strip()

    # Удаляем пробелы в числах
    value_str = re.sub(r'\s+', '', value_str)

    # Заменяем точку на запятую
    if '.' in value_str:
        # Проверяем, не является ли точка разделителем тысяч
        parts = value_str.split('.')
        if len(parts) == 2 and parts[1].isdigit() and len(parts[1]) <= 3:
            value_str = value_str.replace('.', ',')

    return value_str

def parse_main_table(soup, university_name):
    """Парсит основную таблицу с id='result' - берет категорию из названия показателя"""
    main_table = soup.find('table', {'id': 'result'})
    data_rows = []

    if main_table:
        rows = main_table.find_all('tr')[2:]  # Пропускаем заголовки

        for row in rows:
            cells = row.find_all(['td', 'th'])
            if len(cells) < 3:
                continue

            # Извлекаем полный текст из первой ячейки (с тегами)
            first_cell = cells[0]
            first_cell_html = str(first_cell)

            # Получаем текст с HTML тегами для извлечения категории
            full_text_with_html = first_cell_html

            # Извлекаем название показателя с HTML
            # Находим текст между <td class='n'> и тегом <p>
            match = re.search(r'<td[^>]*>(.*?)<p', full_text_with_html, re.DOTALL)
            if match:
                indicator_with_category = match.group(1).strip()
            else:
                # Если нет тега <p>, берем весь текст
                indicator_with_category = first_cell.get_text(separator=' ', strip=True)

            # Очищаем от HTML тегов для получения чистого текста
            indicator_with_category_clean = re.sub(r'<[^>]+>', '', indicator_with_category).strip()

            # Определяем категорию из названия показателя
            category = get_category_from_indicator_name(indicator_with_category_clean)

            # Если не удалось определить категорию, используем стандартный метод
            if not category or category == '':
                category = 'ОСНОВНЫЕ ПОКАЗАТЕЛИ'

            # Извлекаем код и описание
            # Ищем код (E.1, E.2 и т.д.)
            code_match = re.search(r'E\.\d+', indicator_with_category_clean)
            code = code_match.group(0) if code_match else ""

            # Извлекаем описание из тега <p>
            description = ""
            p_tag = first_cell.find('p')
            if p_tag:
                description = p_tag.get_text(strip=True)
            else:
                # Если нет тега <p>, берем текст после точки
                parts = indicator_with_category_clean.split('.')
                if len(parts) > 1:
                    description = '.'.join(parts[1:]).strip()
                else:
                    description = indicator_with_category_clean

            # Формируем полное название показателя
            if code and description:
                full_indicator = f"{code} {description}"
            elif code:
                full_indicator = code
            else:
                full_indicator = description

            # Определяем единицу измерения
            unit = ''
            desc_lower = description.lower()
            if 'балл' in desc_lower:
                unit = 'балл'
            elif '%' in desc_lower or 'удельный вес' in desc_lower:
                unit = '%'
            elif 'тыс.руб' in desc_lower or 'тыс. руб' in desc_lower:
                unit = 'тыс.руб.'

            # Извлекаем значения за годы
            years = ['2021', '2022', '2023', '2024', '2025']

            for i, year in enumerate(years):
                cell_idx = i + 1
                if cell_idx < len(cells):
                    raw_value = cells[cell_idx].get_text(strip=True)

                    # Для 2025 года отделяем значение от динамики
                    if year == '2025' and '|' in raw_value:
                        raw_value = raw_value.split('|')[0].strip()

                    # Очищаем значение
                    clean_val, clean_unit = clean_value(raw_value, unit)
                    final_unit = clean_unit if clean_unit else unit

                    # Преобразуем в русский формат
                    clean_val = convert_to_russian_format(clean_val)

                    if clean_val:
                        data_rows.append({
                            'Вуз': university_name,
                            'Показатель': full_indicator,
                            'Значение': clean_val,
                            'Ед.изм.': final_unit,
                            'Год': year,
                            'Категория': category
                        })

    return data_rows

def parse_napde_tables(soup, university_name):
    """Парсит все таблицы с классом 'napde' - использует теги subsection"""
    napde_tables = soup.find_all('table', {'class': 'napde'})
    data_rows = []

    for table in napde_tables:
        # Для таблиц napde используем определение категории через теги subsection
        category = get_category_from_subsection(soup, table)
        if not category:
            category = categorize_by_content(table)

        rows = table.find_all('tr')

        for row in rows:
            cells = row.find_all('td')
            if len(cells) < 4:
                continue

            # Пропускаем заголовки
            first_cell_text = cells[0].get_text(strip=True)
            if first_cell_text in ['№ п/п', '№', '']:
                continue

            # Извлекаем данные
            indicator_code = cells[0].get_text(strip=True)
            indicator_name = cells[1].get_text(strip=True)
            raw_unit = cells[2].get_text(strip=True)
            raw_value = cells[3].get_text(strip=True)

            full_indicator = f"{indicator_code} {indicator_name}"

            # Очищаем значение
            clean_val, clean_unit = clean_value(raw_value, raw_unit)

            # Определяем единицу измерения
            if not clean_unit:
                name_lower = indicator_name.lower()
                if '%' in name_lower or 'удельный вес' in name_lower:
                    clean_unit = '%'
                elif 'балл' in name_lower:
                    clean_unit = 'балл'
                elif 'тыс.руб' in name_lower:
                    clean_unit = 'тыс.руб.'
                elif any(word in name_lower for word in ['человек', 'численность']):
                    clean_unit = 'человек'
                elif 'м²' in name_lower or 'м2' in name_lower:
                    clean_unit = 'м²'

            # Преобразуем в русский формат
            clean_val = convert_to_russian_format(clean_val)

            if clean_val:
                data_rows.append({
                    'Вуз': university_name,
                    'Показатель': full_indicator,
                    'Значение': clean_val,
                    'Ед.изм.': clean_unit,
                    'Год': '2025',
                    'Категория': category
                })

    return data_rows

def parse_analis_dop_table(soup, university_name):
    """Парсит дополнительную таблицу с id='analis_dop'"""
    analis_table = soup.find('table', {'id': 'analis_dop'})
    data_rows = []

    if analis_table:
        rows = analis_table.find_all('tr')
        current_category = 'ОБРАЗОВАТЕЛЬНАЯ ДЕЯТЕЛЬНОСТЬ'  # Начальная категория

        for row in rows:
            # Проверяем, является ли строка заголовком категории
            category_cell = row.find('td', {'class': 'sec'})
            if category_cell:
                category_text = category_cell.text.strip()
                # Определяем категорию по заголовку
                if 'Образовательная деятельность' in category_text:
                    current_category = 'ОБРАЗОВАТЕЛЬНАЯ ДЕЯТЕЛЬНОСТЬ'
                elif 'Научная деятельность' in category_text:
                    current_category = 'НАУЧНАЯ ДЕЯТЕЛЬНОСТЬ'
                elif 'Кадровый потенциал' in category_text:
                    current_category = 'СТРУКТУРА УНИВЕРСИТЕТА'
                elif 'Международная деятельность' in category_text:
                    current_category = 'МЕЖДУНАРОДНАЯ ДЕЯТЕЛЬНОСТЬ'
                elif 'Финансово-экономическая' in category_text or 'Финансовая' in category_text:
                    current_category = 'ФИНАНСОВАЯ ОТЧЕТНОСТЬ'
                continue

            # Пропускаем строки заголовков таблицы
            cells = row.find_all('td')
            if len(cells) < 4:
                continue

            # Пропускаем строку с цифрами 1,2,3,4
            if cells[0].text.strip() == '1' and cells[1].text.strip() == '2':
                continue

            # Извлекаем данные
            number = cells[0].text.strip()
            indicator_name = cells[1].text.strip()
            raw_unit = cells[2].text.strip()
            raw_value = cells[3].text.strip()

            # Проверяем, что это строка с данными (не заголовок)
            if number and number.isdigit() and indicator_name and raw_value:
                # Формируем полное название показателя
                full_indicator = f"{number} {indicator_name}"

                # Очищаем значение и единицу измерения
                clean_val, clean_unit = clean_value(raw_value, raw_unit)

                # Определяем единицу измерения
                if not clean_unit:
                    name_lower = indicator_name.lower()
                    if '%' in name_lower or 'доля' in name_lower:
                        clean_unit = '%'
                    elif 'балл' in name_lower:
                        clean_unit = 'балл'
                    elif any(word in name_lower for word in ['тыс.руб', 'заработная', 'оплат']):
                        clean_unit = 'тыс.руб.'
                    elif any(word in name_lower for word in ['человек', 'численность', 'студент', 'работник']):
                        clean_unit = 'человек'
                    elif any(word in name_lower for word in ['ед.', 'количество', 'число', 'предприятий']):
                        clean_unit = 'ед.'

                # Преобразуем в русский формат
                clean_val = convert_to_russian_format(clean_val)

                if clean_val:
                    data_rows.append({
                        'Вуз': university_name,
                        'Показатель': full_indicator,
                        'Значение': clean_val,
                        'Ед.изм.': clean_unit,
                        'Год': '2025',  # Все показатели из этой таблицы за 2025 год
                        'Категория': current_category
                    })

    return data_rows

def save_to_excel(df, filename):
    """Сохраняет DataFrame в Excel с правильным форматированием"""
    wb = Workbook()

    # Удаляем лист по умолчанию
    wb.remove(wb.active)

    # 1. Основной лист со всеми данными
    ws_all = wb.create_sheet(title="Все данные")

    # Записываем заголовки
    headers = list(df.columns)
    ws_all.append(headers)

    # Записываем данные
    for row in dataframe_to_rows(df, index=False, header=False):
        ws_all.append(row)

    # Применяем форматирование
    for row in ws_all.iter_rows(min_row=2, max_row=ws_all.max_row):
        # Колонка "Год" (индекс 4) - числовой формат
        year_cell = row[4]
        year_cell.number_format = '0'
        try:
            if year_cell.value and str(year_cell.value).isdigit():
                year_cell.value = int(year_cell.value)
        except:
            pass

        # Колонка "Значение" (индекс 2) - числовой формат с запятой
        value_cell = row[2]
        if value_cell.value:
            try:
                val_str = str(value_cell.value).replace(',', '.')
                val_str = re.sub(r'\s+', '', val_str)
                if val_str:
                    num_val = float(val_str)
                    value_cell.value = num_val
                    # Устанавливаем формат с запятой
                    value_cell.number_format = '#,##0.00' if '.' in val_str else '0'
            except:
                pass

    # 2. Листы по категориям
    for category in df['Категория'].unique():
        category_df = df[df['Категория'] == category]
        # Создаем безопасное имя листа
        sheet_name = re.sub(r'[^\w\s-]', '', category)[:31]
        if not sheet_name:
            sheet_name = f"Категория_{hash(category) % 1000}"

        ws_cat = wb.create_sheet(title=sheet_name)
        ws_cat.append(headers)

        for row in dataframe_to_rows(category_df, index=False, header=False):
            ws_cat.append(row)

        # Применяем то же форматирование
        for row in ws_cat.iter_rows(min_row=2, max_row=ws_cat.max_row):
            year_cell = row[4]
            year_cell.number_format = '0'
            try:
                if year_cell.value and str(year_cell.value).isdigit():
                    year_cell.value = int(year_cell.value)
            except:
                pass

            value_cell = row[2]
            if value_cell.value:
                try:
                    val_str = str(value_cell.value).replace(',', '.')
                    val_str = re.sub(r'\s+', '', val_str)
                    if val_str:
                        num_val = float(val_str)
                        value_cell.value = num_val
                        value_cell.number_format = '#,##0.00' if '.' in val_str else '0'
                except:
                    pass

    # Сохраняем файл
    wb.save(filename)
    return filename

def main():
    url = 'https://monitoring.miccedu.ru/iam/2025/_vpo/inst.php?id=113437'
    '''
    вуз             | id
    --------------------
    АГУ             |  1
    Воронежский ГУ  | 45
    Вятский ГУ      | 50
    КБГУ            | 85
    Мордовский ГУ   |127
    Тольяттинский ГУ|291
    Томский         |294
    Тюменский       |302
    ЮФУ             |337
    СКФУ            |266
    Марийский       |124
    Севастопольский |113437
    '''

    print("="*80)
    print("ВЫГРУЗКА ДАННЫХ В ФОРМАТАХ XLSX И CSV")
    print("="*80)

    # Загружаем страницу
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except Exception as e:
        print(f"Ошибка загрузки страницы: {e}")
        return None

    soup = BeautifulSoup(response.text, "html.parser")

    # Получаем название вуза
    university_name = get_university_name(soup)
    print(f"Вуз: {university_name}")

    # Парсим данные
    print("\nИзвлечение данных...")

    # Основная таблица - использует категорию из названия показателя
    print("Основная таблица (id='result')...")
    main_data = parse_main_table(soup, university_name)
    print(f"Основная таблица: {len(main_data)} записей")

    # Таблицы napde - используют теги subsection
    print("Таблицы 'napde'...")
    napde_data = parse_napde_tables(soup, university_name)
    print(f"Таблицы 'napde': {len(napde_data)} записей")

    # Дополнительная таблица analis_dop
    print("Дополнительная таблица (id='analis_dop')...")
    analis_data = parse_analis_dop_table(soup, university_name)
    print(f"Таблица 'analis_dop': {len(analis_data)} записей")

    # Объединяем все данные
    all_data = main_data + napde_data + analis_data

    if not all_data:
        print("\nОШИБКА: Не удалось извлечь данные!")
        return None

    # Создаем DataFrame
    df = pd.DataFrame(all_data)

    # Очищаем и форматируем данные
    df['Значение'] = df['Значение'].apply(convert_to_russian_format)
    df['Ед.изм.'] = df['Ед.изм.'].fillna('').apply(lambda x: str(x).strip())

    # Сортируем
    df = df.sort_values(['Категория', 'Показатель', 'Год'])

    # Выводим статистику
    print("\n" + "="*80)
    print("СТАТИСТИКА ВЫГРУЗКИ")
    print("="*80)
    print(f"Всего записей: {len(df)}")

    print("\nРаспределение по категориям:")
    for category, count in df['Категория'].value_counts().items():
        print(f"  {category}: {count}")

    print("\nРаспределение по годам:")
    for year, count in df['Год'].value_counts().items():
        print(f"  {year}: {count}")

    # Показываем примеры из разных таблиц
    print("\n" + "="*80)
    print("ПРИМЕРЫ ДАННЫХ")
    print("="*80)

    # Примеры из основной таблицы (E. показатели)
    print("\nОсновная таблица (E. показатели):")
    main_table_data = df[df['Показатель'].str.contains('E\.', na=False)].head(5)
    for _, row in main_table_data.iterrows():
        indicator = row['Показатель']
        if len(indicator) > 80:
            indicator = indicator[:77] + "..."
        print(f"{row['Вуз']}\t{indicator}\t{row['Значение']}\t{row['Ед.изм.']}\t{row['Год']}\t{row['Категория']}")

    # Примеры из таблицы analis_dop
    print("\nТаблица 'analis_dop' (номера 1-48):")
    analis_table_data = df[df['Показатель'].str.contains('^\d+ ', na=False)].head(5)
    for _, row in analis_table_data.iterrows():
        indicator = row['Показатель']
        if len(indicator) > 80:
            indicator = indicator[:77] + "..."
        print(f"{row['Вуз']}\t{indicator}\t{row['Значение']}\t{row['Ед.изм.']}\t{row['Год']}\t{row['Категория']}")

    # Сохраняем в форматах
    print("\n" + "="*80)
    print("СОХРАНЕНИЕ ДАННЫХ")
    print("="*80)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = re.sub(r'[^\w\s-]', '', university_name)
    safe_name = re.sub(r'[-\s]+', '_', safe_name).strip('-_')

    # 1. Сохраняем в Excel (XLSX)
    excel_filename = f"{safe_name}_{timestamp}.xlsx"
    try:
        save_to_excel(df, excel_filename)
        print(f"✓ Excel файл сохранен: {excel_filename}")
        print(f"  - Формат: XLSX")
        print(f"  - Листы: Все данные + отдельные листы по категориям")
        print(f"  - Форматирование: числа с запятой, год как число")
    except Exception as e:
        print(f"✗ Ошибка сохранения Excel: {e}")
        try:
            df.to_excel(excel_filename, index=False)
            print(f"✓ Excel файл сохранен (простой метод): {excel_filename}")
        except Exception as e2:
            print(f"✗ Ошибка простого сохранения Excel: {e2}")

    # 2. Сохраняем в CSV
    csv_filename = f"{safe_name}_{timestamp}.csv"
    try:
        df.to_csv(csv_filename, index=False, sep=';', encoding='utf-8-sig')
        print(f"\n✓ CSV файл сохранен: {csv_filename}")
        print(f"  - Формат: CSV (UTF-8 с BOM)")
        print(f"  - Разделитель: точка с запятой (;)")
        print(f"  - Кодировка: utf-8-sig")
        print(f"  - Числа: с запятой как десятичным разделителем")
    except Exception as e:
        print(f"✗ Ошибка сохранения CSV: {e}")

    print("\n" + "="*80)
    print("ИСТОЧНИКИ ДАННЫХ:")
    print("="*80)
    print("1. Основная таблица (id='result'):")
    print("   - Основные показатели E.1-E.8 за 2021-2025 годы")
    print("   - Категория из названия показателя")

    print("\n2. Таблицы 'napde':")
    print("   - Детализированные показатели по направлениям")
    print("   - Категория из тегов <span class='subsection'>")

    print("\n3. Таблица 'analis_dop':")
    print("   - Дополнительные показатели (номера 1-48)")
    print("   - Категория из тегов <td class='sec'>")

    print("\n" + "="*80)
    print("ВЫГРУЗКА ЗАВЕРШЕНА!")
    print("="*80)

    return df

# Запуск программы
if __name__ == "__main__":
    df = main()

    # Дополнительная информация
    if df is not None:
        print("\n" + "="*80)
        print("ДОПОЛНИТЕЛЬНАЯ ИНФОРМАЦИЯ")
        print("="*80)
        print("Категории для основных показателей (E.1-E.8):")

        # Фильтруем только E. показатели
        e_indicators = df[df['Показатель'].str.contains('^E\.', na=False)]
        unique_e_categories = e_indicators[['Показатель', 'Категория']].drop_duplicates()

        for _, row in unique_e_categories.iterrows():
            # Обрезаем длинные названия
            indicator_short = row['Показатель']
            if len(indicator_short) > 70:
                indicator_short = indicator_short[:67] + "..."
            print(f"  {indicator_short}")
            print(f"    → Категория: {row['Категория']}")

