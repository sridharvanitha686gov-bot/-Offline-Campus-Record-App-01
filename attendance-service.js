const attendanceService = (() => {
    function mapRecord(record) {
        return {
            student: record.student_id,
            date: record.date,
            status: record.status,
            sync: record.sync_status,
            group: record.course,
            subject: record.subject || "",
            notes: record.notes || ""
        };
    }

    async function request(options) {
        const response = await fetch("/attendance", options);
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Attendance request failed");
        }

        return data;
    }

    return {
        async list() {
            const records = await request();
            return records.map(mapRecord);
        },

        async add({student, date, status, group, subject, notes}) {
            const record = await request({
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    student_id: student,
                    date,
                    status,
                    group,
                    subject,
                    notes
                })
            });

            return mapRecord(record);
        }
    };
})();
