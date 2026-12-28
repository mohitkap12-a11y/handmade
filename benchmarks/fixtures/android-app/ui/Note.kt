package app.notes
import androidx.compose.material3.*
import androidx.compose.runtime.Composable

@Composable
fun NoteRow(note: Note, vm: NotesModel) {
    Icon(Icons.Default.Delete, null, Modifier.clickable { vm.delete(note) }) // seed: AN4
    IconButton(onClick = { vm.pin(note) }) { Icon(Icons.Default.PushPin, contentDescription = null) } // seed: AN5
    Text(note.title, color = Color(0xFF222222)) // seed: V3
    IconButton(onClick = { vm.share(note) }) { Icon(Icons.Default.Share, contentDescription = "Share note") }
    Text(note.body, color = MaterialTheme.colorScheme.onSurface)
}
