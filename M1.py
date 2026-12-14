import json
import math

with open("Milestone1_input.json", "r") as file:
    data = json.load(file)

def hexa(care_areas, s):
    dx = 1.5 * s
    dy = math.sqrt(3) * s
    centers = set()

    for area in care_areas:
        x, y, w, h = area
        
        i_min = math.floor((x - s) / dx)
        i_max = math.ceil((x + w + s) / dx)
        
        for i in range(i_min, i_max + 1):
            cx = i * dx
            y_off = (dy / 2) if (i % 2 != 0) else 0
            

            j_min = math.floor((y - dy / 2 - y_off) / dy)
            j_max = math.ceil((y + h + dy / 2 - y_off) / dy)
            
            for j in range(j_min, j_max + 1):
                cy = j * dy + y_off
                

                if (x - s <= cx <= x + w + s) and (y - dy / 2 <= cy <= y + h + dy / 2):
                    centers.add((round(cx, 6), round(cy, 6)))


    return [list(center) for center in sorted(centers)]

res = []
for item in data:
    s = item["side"]
    all_centers = hexa(item["care_areas"], s)
    res.append(all_centers)

output_data = res[0] if len(res) == 1 else res

with open("output.json", "w") as op:
    json.dump(output_data, op, indent=2)
