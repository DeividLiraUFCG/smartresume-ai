import { Component } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App {
  text: string = '';
  loading: boolean = false;
  result: any = null;

  constructor(private http: HttpClient) {}

  analyzeText() {
    if (!this.text.trim()) return;

    this.loading = true;
    this.result = null;

    this.http.post('http://127.0.0.1:8000/analyze', {
      text: this.text
    }).subscribe({
      next: (response) => {
        this.result = response;
        this.loading = false;
      },
      error: (error) => {
        console.error('Erro ao analisar texto:', error);
        this.loading = false;
      }
    });
  }
}
