// <!-- <section class="chat-page">
//   <h2>💬 Chat</h2>

//   <div class="chat-box">
//     @for (msg of messages; track $index) {
//       <div class="message" [class.user]="msg.role === 'user'" [class.assistant]="msg.role === 'assistant'">
//         <div class="bubble">
//           <strong>{{ msg.role === 'user' ? 'You' : 'Bot' }}</strong>
//           <p>{{ msg.content }}</p>

//           @if (msg.sources && msg.sources.length > 0) {
//             <div class="sources">
//               <h4>📚 Sources</h4>

//               @for (source of msg.sources; track $index) {
//                 <div class="source-card">
//                   <strong>{{ source.source }}</strong>

//                   @if (source.page !== undefined) {
//                     <span> · page {{ source.page + 1 }}</span>
//                   }

//                   @if (source.score !== undefined) {
//                     <span> · score {{ source.score }}</span>
//                   }

//                   <p>{{ source.chunk }}</p>
//                 </div>
//               }
//             </div>
//           }
//         </div>
//       </div>
//     }

//     @if (loading) {
//       <div class="message assistant">
//         <div class="bubble">⏳ Generating...</div>
//       </div>
//     }
//   </div>

//   <div class="controls">
//     <input
//       [(ngModel)]="question"
//       (keyup.enter)="sendQuestion()"
//       placeholder="Ask a question about your documents..."
//     />

//     <button (click)="sendQuestion()" [disabled]="loading">
//       Ask ➤
//     </button>
//   </div>

//   <label class="hyde">
//     <input type="checkbox" [(ngModel)]="useHyde" />
//     Use HyDE
//   </label>

//   @if (tokenInfo) {
//     <p class="token-info">🔢 {{ tokenInfo }}</p>
//   }

//   <button class="clear" (click)="clearChat()">🗑️ Clear Chat</button>
// </section> -->



import { ComponentFixture, TestBed } from '@angular/core/testing';

import { ChatComponent } from './chat.component';

describe('ChatComponent', () => {
  let component: ChatComponent;
  let fixture: ComponentFixture<ChatComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [ChatComponent]
    })
    .compileComponents();

    fixture = TestBed.createComponent(ChatComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});


