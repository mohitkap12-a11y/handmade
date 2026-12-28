# Worst-case data: a table row

## ❌ Bad (designed with "Jane Cooper, $120")
```html
<div class="row" style="display:flex">
  <img src="{avatar}" width="32"><span>{name}</span><span>{email}</span>
  <span>{amount}</span><button>Remind</button>
</div>
```
**With real data:** a long email pushes Remind off the screen. A missing avatar shows the broken-image mark. A missing amount prints `$NaN`. Amounts don't line up. At 390 px the row is 640 px wide.

## ✅ Good
```html
<tr>
  <th scope="row">
    <span class="avatar" aria-hidden="true">{initials(name)}</span>
    <span class="who"><b>{name}</b><small title="{email}">{email}</small></span>
  </th>
  <td class="num">{amount == null ? "Not billed yet" : money(amount, currency)}</td>
  <td><button aria-label="Remind {name}">Remind</button></td>
</tr>
```
```css
.who { min-width: 0; display: grid; }
.who b { overflow-wrap: anywhere; }                              /* names wrap */
.who small { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; } /* emails are recognised, so they can be cut */
.num { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }
```
**Why it's better:** each value has a decision behind it. Names wrap, emails shorten with the full value available, money never breaks, and "no value" says so instead of pretending to be zero.
