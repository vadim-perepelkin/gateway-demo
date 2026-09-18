import http from 'k6/http';
import { sleep } from 'k6';

export const options = {
    duration: '87600h',
    vus: 1
};

let counter = 0;
let failCounter = 0;

export default function () {
  const response = http.get('http://localhost:80/probe');

  counter++;
  if (response.status !== 200) failCounter++;

  if (counter === 300) {
      console.log(`Fail rate: ${failCounter * 100 / counter}`);
      counter = 0;
      failCounter = 0;
  }

  sleep(0.001);
}