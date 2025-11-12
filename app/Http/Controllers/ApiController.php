<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;

class ApiController extends Controller
{
    public function execute(Request $request)
    {
        $action = $request->input('action');

        switch ($action) {
            case 'calculate_sum':
                $a = $request->input('a');
                $b = $request->input('b');
                return response()->json(['result' => $a + $b]);

            case 'get_weather':
                $city = $request->input('city');
                return response()->json(['result' => "The weather in $city is sunny ☀️"]);

            case 'say_hello':
                return response()->json(['result' => "Hello from Laravel 👋"]);

            default:
                return response()->json(['result' => 'Unknown action'], 400);
        }
    }
}
