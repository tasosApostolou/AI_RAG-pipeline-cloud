import { Routes } from '@angular/router';
import { ChatComponent } from './pages/chat/chat.component';
import { UploadComponent } from './pages/upload/upload.component';
import { StatsComponent } from './pages/stats/stats.component';
import { SettingsComponent } from './pages/settings/settings.component';

export const routes: Routes = [
  { path: '', component: ChatComponent },
  { path: 'upload', component: UploadComponent },
  { path: 'stats', component: StatsComponent },
  { path: 'settings', component: SettingsComponent },
];