// Both UI languages and the course list; also run on a phone-sized viewport (project "phone").
import { test, expect } from '@playwright/test'
import { chooseLanguage, course } from './helpers.js'

test('the course list switches between English and German and keeps the choice', async ({ page }) => {
  await page.goto('/')
  await expect(page.getByRole('heading', { name: 'Hello! What are you learning today?' })).toBeVisible()
  await expect(page.getByText('You are learning as a guest')).toBeVisible()
  await chooseLanguage(page, 'DE')
  await expect(page.getByRole('heading', { name: 'Hallo! Was lernst du heute?' })).toBeVisible()
  await page.reload()
  await expect(page.getByRole('heading', { name: 'Hallo! Was lernst du heute?' })).toBeVisible()
  await page.getByRole('button', { name: new RegExp(course.title) }).click()
  await expect(page.getByRole('button', { name: 'Heute' })).toBeVisible()
  await expect(page.getByRole('button', { name: 'Tagessitzung starten' }).first()).toBeVisible()
  await chooseLanguage(page, 'EN')
  await expect(page.getByRole('button', { name: 'Today' })).toBeVisible()
})
