    export async function apiDetail(res) {
      try {
        const data = await res.json();
        if (data && typeof data.detail === "string") return data.detail;
        if (data && Array.isArray(data.detail)) return data.detail.map((d) => d.msg).join("; ");
      } catch { /* nije JSON */ }
      return "Greška " + res.status + ": " + res.statusText;
    }
