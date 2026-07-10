class IntelligenceParser:

    def parse(self, response: str):

        result = {
            "title": "",
            "summary": "",
            "significance": "",
            "comparison": "",
            "why_it_matters": "",
            "tags": []
        }

        current = None

        for line in response.splitlines():

            line = line.strip()

            if not line:
                continue

            if line.startswith("TITLE:"):
                current = "title"
                result[current] = line.replace("TITLE:", "").strip()
                continue

            if line.startswith("SUMMARY:"):
                current = "summary"
                result[current] = line.replace("SUMMARY:", "").strip()
                continue

            if line.startswith("SIGNIFICANCE:"):
                current = "significance"
                result[current] = line.replace("SIGNIFICANCE:", "").strip()
                continue

            if line.startswith("COMPARISON:"):
                current = "comparison"
                result[current] = line.replace("COMPARISON:", "").strip()
                continue

            if line.startswith("WHY_IT_MATTERS:"):
                current = "why_it_matters"
                result[current] = line.replace("WHY_IT_MATTERS:", "").strip()
                continue

            if line.startswith("TAGS:"):
                tags = line.replace("TAGS:", "").strip()
                result["tags"] = [
                    tag.strip()
                    for tag in tags.split(",")
                    if tag.strip()
                ]
                current = None
                continue

            if current:
                result[current] += "\n" + line

        return result