# Android: delete with undo

## ❌ Bad
```kotlin
Icon(Icons.Default.Delete, null, Modifier.size(24.dp).clickable { vm.delete(item) })
```
**Problems:** a 24 dp target, no name for TalkBack, gone at once with no way back, and a failure nobody sees.

## ✅ Good
```kotlin
IconButton(onClick = { vm.delete(item) }) {               // 48 dp by default
    Icon(Icons.Default.Delete, contentDescription = stringResource(R.string.delete_item, item.title))
}

LaunchedEffect(Unit) {
    vm.events.collect { e ->
        when (e) {
            is Deleted -> {
                val r = snackbar.showSnackbar(
                    message = context.getString(R.string.deleted_item, e.title),
                    actionLabel = context.getString(R.string.undo),
                    duration = SnackbarDuration.Long)
                if (r == SnackbarResult.ActionPerformed) vm.restore(e.id) else vm.commitDelete(e.id)
            }
            is DeleteFailed -> snackbar.showSnackbar(context.getString(R.string.delete_failed, e.title))
        }
    }
}

Scaffold(snackbarHost = { SnackbarHost(snackbar) }) { inner ->
    LazyColumn(contentPadding = inner) {
        items(list, key = { it.id }) { Row(Modifier.animateItem()) { /* … */ } }
    }
}
```
**Why it's better:** the row leaves at once and can come back. The real delete waits for the snackbar to go. `Scaffold` keeps the snackbar and list clear of the system bars. Keys let the list close the gap instead of jumping.
