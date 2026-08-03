package main

import (
	"fmt"
	"math/rand"
	"runtime"
	"strings"
	"sync"
	"time"
)

var MSG_N int = 10

func main() {
	q := NewQueue()

	cBill := "bill"
	q.AddConsumer(cBill, 0)

	cLois := "lois"
	q.AddConsumer(cLois, 0)

	var wg sync.WaitGroup
	done := make(chan struct{})

	wg.Go(func() {
		for i := range MSG_N {
			q.Publish(fmt.Sprintf("Hello, this is message %d", i))
			time.Sleep(time.Duration(rand.Intn(10)) * time.Millisecond)
		}
		close(done)
	})

	wg.Go(func() {
		for {
			msg, offset, ok := q.Read(cBill)
			if !ok {
				select {
				case <-done:
					return
				default:
					runtime.Gosched()
					continue
				}
			}
			fmt.Print(cBill + " received: ")
			fmt.Println(msg)
			q.Commit(cBill, offset)
			time.Sleep(time.Duration(rand.Intn(10)) * time.Millisecond)
		}
	})

	wg.Go(func() {
		for {
			msg, offset, ok := q.Read(cLois)
			if !ok {
				select {
				case <-done:
					return
				default:
					runtime.Gosched()
					continue
				}
			}
			fmt.Print(cLois + " received: ")
			fmt.Println(msg)
			q.Commit(cLois, offset)
			time.Sleep(time.Duration(rand.Intn(10)) * time.Millisecond)
		}
	})

	wg.Wait()
}

type Queue struct {
	m sync.RWMutex

	messages  []string
	consumers map[string]int
}

func NewQueue() *Queue {
	return &Queue{
		messages:  make([]string, 0),
		consumers: make(map[string]int),
	}
}

func (q *Queue) AddConsumer(id string, offset int) {
	q.m.Lock()
	defer q.m.Unlock()

	q.consumers[id] = offset
}

func (q *Queue) Publish(message string) {
	q.m.Lock()
	defer q.m.Unlock()

	q.messages = append(q.messages, message)
}

func (q *Queue) Read(id string) (msg string, offset int, ok bool) {
	q.m.RLock()
	defer q.m.RUnlock()

	offset, ok = q.consumers[id]
	if offset >= len(q.messages) {
		return "", offset, false
	}
	return q.messages[offset], offset, true
}

func (q *Queue) Commit(id string, offset int) {
	q.m.Lock()
	defer q.m.Unlock()
	q.consumers[id] = offset + 1
}

func (q *Queue) String() string {
	var b strings.Builder

	for _, msg := range q.messages {
		b.WriteString(msg)
	}

	return b.String()
}
