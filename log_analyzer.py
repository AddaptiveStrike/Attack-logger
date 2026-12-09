import json
failed_counts = {}
total_requests = {}
blacklist = []
try:
    with open("attack.log", "r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue
            parts = line.strip().split(" | ")
            ip = parts[1]
            status = parts[2] #считает сколько трафика было ВСЕГО отправлено
            if ip in total_requests:
                total_requests[ip] += 1
            else:
                total_requests[ip] = 1 #счет неудачных попыток
            if status == "FAILED":
                if ip in failed_counts:
                    failed_counts[ip] += 1
                else:
                    failed_counts[ip] = 1
    print("Сводка атак брутфорса:")
    for ip, count in failed_counts.items():
        if count >= 5:
            print(f" Блокировка по IP: {ip} совершил {count} неудачных попыток (брутфорс)!")
            blacklist.append({"ip": ip, "reason": "Brute-force", "attempts": count})
    print("\nСводка DDoS-атак:")
    for ip, total in total_requests.items():
        if total >= 10:
            print(f" Блокировка (DDoS): IP {ip} отправил {total} запросов подряд")
            blacklist.append({"ip": ip, "reason": "DDoS flood", "requests": total})
    with open("blacklist.json", "w", encoding="utf-8") as json_file: #сохраняем в файл для ЧС
        json.dump(blacklist, json_file, indent=4, ensure_ascii=False)
    print(f"\n Чёрный список сохранён в blacklist.json (всего в бане: {len(blacklist)})")
except FileNotFoundError:
    print("Ошибка: файл логов attack.log не найден!")
