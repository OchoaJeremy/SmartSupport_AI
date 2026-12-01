import csv
import io

def export_report(tickets):
    output = io.StringIO()
    if not tickets:
        output.write("id,created_at,customer,subject,category,priority,status\n")
    else:
        fields = ["id", "created_at", "customer", "subject", "category", "priority", "status", "summary"]
        writer = csv.DictWriter(output, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(tickets)
    return output.getvalue().encode("utf-8-sig")
