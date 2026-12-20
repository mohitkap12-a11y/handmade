const { app, BrowserWindow, ipcMain } = require('electron');
const fs = require('fs');

app.whenReady().then(() => { // seed: E1
  const win = new BrowserWindow({ width: 900, height: 600 }); // seed: E2
  win.loadFile('index.html');
});

ipcMain.handle('read-history', () => {
  return fs.readFileSync(app.getPath('userData') + '/history.json', 'utf8'); // seed: E5
});
