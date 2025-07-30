import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-home',
  standalone: true,
  imports: [
    CommonModule
  ],
  templateUrl: './home.component.html',
  styleUrl: './home.component.css'
})
export class HomeComponent {
  citizens_url = "http://192.168.1.111:8080/api/v1/citizens/";
  citizens = [];
  constructor() {
    fetch(this.citizens_url)
      .then(response => response.json())
      .then(data => {
        this.citizens = data;
      });
  }
}
