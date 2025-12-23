import { readFile } from 'fs/promises'
import { join } from 'path'

export default defineEventHandler(async (event) => {
  const hw = getRouterParam(event, 'hw')
  const task = getRouterParam(event, 'task')
  const query = getQuery(event)
  const fileType = query.type || 'png' // png, txt
  
  if (!hw || !task) {
    throw createError({
      statusCode: 400,
      message: 'Missing hw or task parameter'
    })
  }

  // Путь к корню проекта (на уровень выше frontend)
  // Если мы в папке frontend, поднимаемся на уровень выше
  let projectRoot = process.cwd()
  if (projectRoot.endsWith('frontend') || projectRoot.includes('/frontend/')) {
    projectRoot = join(projectRoot, '..')
  }
  let filePath: string

  if (hw === 'hw1') {
    if (fileType === 'txt' && (task === 'task10' || task.includes('report'))) {
      filePath = join(projectRoot, 'outputs', 'hw1', 'task10_report.txt')
    } else {
      // Имя файла может быть task01_frames, task03_throughput и т.д.
      // Проверяем, есть ли уже расширение
      const taskFile = task.endsWith('.png') ? task : `${task}.png`
      filePath = join(projectRoot, 'outputs', 'hw1', taskFile)
    }
  } else if (hw === 'hw2') {
    const variant = query.variant // 'a' or 'b'
    const method = query.method // для variant_a: 'window', 'motion', 'median'
    
    if (variant === 'a') {
      filePath = join(projectRoot, 'outputs', 'hw2', 'variant_a', method || 'window', `${task}.png`)
    } else if (variant === 'b') {
      filePath = join(projectRoot, 'outputs', 'hw2', 'variant_b', `${task}.png`)
    } else {
      throw createError({
        statusCode: 400,
        message: 'Missing variant parameter for hw2'
      })
    }
  } else {
    throw createError({
      statusCode: 400,
      message: 'Invalid hw parameter'
    })
  }

  try {
    const file = await readFile(filePath)
    const ext = filePath.split('.').pop()?.toLowerCase()
    
    if (ext === 'png' || ext === 'jpg' || ext === 'jpeg') {
      setHeader(event, 'Content-Type', `image/${ext === 'jpg' ? 'jpeg' : ext}`)
      return file
    } else if (ext === 'txt') {
      setHeader(event, 'Content-Type', 'text/plain; charset=utf-8')
      return file.toString('utf-8')
    }
    
    return file
  } catch (error: any) {
    throw createError({
      statusCode: 404,
      message: `File not found: ${filePath}`
    })
  }
})

