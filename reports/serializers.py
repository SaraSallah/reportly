def serialize_report(report):
    return {
        "id": report.id,
        "topic": report.topic,
        "status": report.status,
        "result": report.result,
        "created_at": report.created_at,
    }
