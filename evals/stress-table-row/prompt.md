---
description: Find what real data breaks in a table row
tags: [audit, web, stress]
max_turns: 12
allowed_tools: [Read, Skill]
---

This row is fine with my test data. What will break with real customers?

```html
<tr style="height:44px">
  <td style="width:120px;white-space:nowrap">{{customer.name}}</td>
  <td>{{invoice.total}}</td>
  <td>{{invoice.items}} item</td>
  <td><img src="{{customer.logo}}" width="24"></td>
  <td><button style="width:64px">Pay</button></td>
</tr>
```
